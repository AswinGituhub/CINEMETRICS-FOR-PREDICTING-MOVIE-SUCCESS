import json
import joblib
import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Any, Tuple
from model_improvement.src.config import (
    MODEL_PATH,
    PIPELINE_PATH,
    METADATA_PATH,
)
from model_improvement.src.feature_engineering import extract_features_and_target


class ImprovedMoviePredictor:
    """
    Inference service class for loading serialized improved pipeline and predicting movie success.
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
                f"Improved model or pipeline artifact missing! Expected at '{self.model_path}'. "
                "Please run model training first: 'python -m model_improvement.src.train_model'"
            )
        
        try:
            self.model = joblib.load(self.model_path)
            self.pipeline = joblib.load(self.pipeline_path)
        except Exception as e:
            raise ValueError(f"Failed to load improved model artifacts: {e}")

        if self.metadata_path.exists():
            with open(self.metadata_path, "r") as f:
                self.metadata = json.load(f)
        else:
            self.metadata = {}

    def predict_single_movie(self, user_input: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run inference on user input parameters for a single movie using the improved pipeline.
        """
        # Parse multiple genres
        genres_list = user_input.get("genres", [user_input.get("primary_genre", "Action")])
        if not genres_list:
            genres_list = ["Drama"]
        genres_json = [{"name": g} for g in genres_list]

        # Parse selected keywords
        kws_list = [{"name": kw} for kw in user_input.get("selected_keywords", [])]
        num_keywords = int(user_input.get("num_keywords", 5))
        # Pad with dummy tags if needed to match the count
        if len(kws_list) < num_keywords:
            kws_list.extend([{"name": "movie"}] * (num_keywords - len(kws_list)))
        keywords_json = kws_list[:max(num_keywords, len(kws_list))]

        # Parse production companies
        comps_list = [{"name": comp} for comp in user_input.get("selected_companies", [])]
        num_companies = int(user_input.get("num_production_companies", 1))
        # Handle major studio flag
        major_studio_fallback = []
        if user_input.get("major_studio", False) and not comps_list:
            comps_list.append({"name": "Warner Bros."})
        # Pad with dummy names
        if len(comps_list) < num_companies:
            comps_list.extend([{"name": "Indie Studio"}] * (num_companies - len(comps_list)))
        companies_json = comps_list[:max(num_companies, len(comps_list))]

        # Convert input dictionary to raw DataFrame format
        raw_df = pd.DataFrame([{
            "budget": float(user_input.get("budget", 30_000_000)),
            "revenue": 0,  # Placeholder, not used in prediction
            "genres": json.dumps(genres_json),
            "release_date": str(user_input.get("release_date", "2025-06-15")),
            "runtime": float(user_input.get("runtime", 110)),
            "original_language": "en" if user_input.get("is_english", True) else "fr",
            "production_companies": json.dumps(companies_json),
            "keywords": json.dumps(keywords_json),
            "production_countries": json.dumps([{"iso_3166_1": "US", "name": "United States"}]) if user_input.get("is_us_production", True) else json.dumps([]),
            "spoken_languages": json.dumps([{"iso_639_1": "en", "name": "English"}]),
            "status": "Released",
        }])

        # Extract features using training lists from metadata
        top_kws = self.metadata.get("top_keywords", None)
        top_comps = self.metadata.get("top_production_companies", None)
        
        processed_df = extract_features_and_target(
            raw_df, 
            filter_valid_financials=False,
            fit_keywords=top_kws,
            fit_companies=top_comps
        )
        
        pre_release_features_list = self.metadata.get("pre_release_features", [])
        X_input = processed_df[pre_release_features_list]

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
            "model_used": "Tuned Random Forest (Improved)",
            "feature_summary": {
                "budget_formatted": f"${user_input.get('budget', 30000000):,.0f}",
                "genres": ", ".join(genres_list),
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
