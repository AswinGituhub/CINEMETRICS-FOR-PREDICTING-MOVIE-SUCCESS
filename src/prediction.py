import json
import joblib
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Any, Tuple
from src.config import (
    MODEL_PATH,
    PIPELINE_PATH,
    METADATA_PATH,
    PRE_RELEASE_FEATURES,
)
from src.feature_engineering import extract_features_and_target


class MoviePredictor:
    """
    Inference service class for loading serialized pipeline and predicting movie success.
    """
    def __init__(
        self,
        model_path: Path = MODEL_PATH,
        pipeline_path: Path = PIPELINE_PATH,
        metadata_path: Path = METADATA_PATH,
    ):
        self.model_path = Path(model_path)
        self.pipeline_path = Path(pipeline_path)
        self.metadata_path = Path(metadata_path)
        
        self.model = None
        self.pipeline = None
        self.metadata = None
        
        self._load_artifacts()

    def _load_artifacts(self):
        """Load trained model, pipeline, and metadata from disk."""
        if not self.model_path.exists() or not self.pipeline_path.exists():
            raise FileNotFoundError(
                f"Model or pipeline artifact missing! Expected at '{self.model_path}'. "
                "Please run model training first: 'python -m src.train_model'"
            )
        
        try:
            self.model = joblib.load(self.model_path)
            self.pipeline = joblib.load(self.pipeline_path)
        except Exception as e:
            raise ValueError(f"Failed to load model artifacts: {e}")

        if self.metadata_path.exists():
            with open(self.metadata_path, "r") as f:
                self.metadata = json.load(f)
        else:
            self.metadata = {}

    def predict_single_movie(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run inference on user input parameters for a single movie.
        
        Args:
            user_input: Dict with keys: budget, primary_genre, release_date, runtime,
                        major_studio, num_production_companies, num_keywords, original_language, etc.
                        
        Returns:
            Dict containing prediction, probability, risk assessment, and metadata.
        """
        # Convert dictionary to raw DataFrame format
        raw_df = pd.DataFrame([{
            "budget": float(user_input.get("budget", 30_000_000)),
            "revenue": 0,  # Placeholder, not used in prediction
            "genres": json.dumps([{"name": user_input.get("primary_genre", "Action")}]),
            "release_date": str(user_input.get("release_date", "2025-06-15")),
            "runtime": float(user_input.get("runtime", 110)),
            "original_language": str(user_input.get("original_language", "en")),
            "production_companies": json.dumps(
                [{"name": "Warner Bros"}] if user_input.get("major_studio", False) 
                else [{"name": "Indie Studio"}] * int(user_input.get("num_production_companies", 1))
            ),
            "keywords": json.dumps([{"name": "movie"}] * int(user_input.get("num_keywords", 5))),
            "production_countries": json.dumps([{"iso_3166_1": "US", "name": "United States"}]) if user_input.get("is_us_production", True) else json.dumps([]),
            "spoken_languages": json.dumps([{"iso_639_1": "en", "name": "English"}]),
            "status": "Released",
        }])

        # Feature engineering
        processed_df = extract_features_and_target(raw_df, filter_valid_financials=False)
        X_input = processed_df[PRE_RELEASE_FEATURES]

        # Pipeline transformation & prediction
        X_proc = self.pipeline.transform(X_input)
        pred_class = int(self.model.predict(X_proc)[0])
        probs = self.model.predict_proba(X_proc)[0]

        prob_success = round(float(probs[1]) * 100, 2)
        prob_unsuccessful = round(float(probs[0]) * 100, 2)

        is_successful = (pred_class == 1)
        prediction_text = "Likely Successful (ROI ≥ 2.0x)" if is_successful else "Likely Unsuccessful (ROI < 2.0x)"

        # Decision confidence score category
        if prob_success >= 75.0 or prob_success <= 25.0:
            confidence = "High Confidence"
        elif prob_success >= 60.0 or prob_success <= 40.0:
            confidence = "Moderate Confidence"
        else:
            confidence = "Low / Borderline"

        return {
            "prediction": prediction_text,
            "is_successful": is_successful,
            "success_probability": prob_success,
            "unsuccessful_probability": prob_unsuccessful,
            "confidence_level": confidence,
            "model_used": "Random Forest Classifier",
            "feature_summary": {
                "budget_formatted": f"${user_input.get('budget', 30000000):,.0f}",
                "genre": user_input.get("primary_genre", "Action"),
                "runtime_mins": user_input.get("runtime", 110),
                "release_year": processed_df["release_year"].iloc[0],
                "release_season": processed_df["release_season"].iloc[0],
                "budget_tier": processed_df["budget_category"].iloc[0],
            },
            "disclaimer": (
                "Decision Support System Notice: This prediction is an algorithmic estimate "
                "based on historical TMDb movie attributes. It provides decision guidance "
                "and does not constitute a guaranteed commercial outcome."
            )
        }
