import pytest
import joblib
from src.config import MODEL_PATH, PIPELINE_PATH, METADATA_PATH
from src.evaluate_model import evaluate_classifier


def test_model_artifacts_exist():
    assert MODEL_PATH.exists(), "Trained model file missing!"
    assert PIPELINE_PATH.exists(), "Preprocessing pipeline file missing!"
    assert METADATA_PATH.exists(), "Model metadata file missing!"


def test_model_loading_and_prediction():
    rf_model = joblib.load(MODEL_PATH)
    pipeline = joblib.load(PIPELINE_PATH)
    
    assert hasattr(rf_model, "predict")
    assert hasattr(rf_model, "predict_proba")
    assert hasattr(pipeline, "transform")
