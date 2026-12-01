import pytest
from src.prediction import MoviePredictor


def test_predictor_service():
    predictor = MoviePredictor()
    
    sample_input = {
        "budget": 40_000_000,
        "primary_genre": "Action",
        "release_date": "2026-07-04",
        "runtime": 125,
        "major_studio": True,
        "num_production_companies": 3,
        "num_keywords": 10,
        "original_language": "English",
        "is_us_production": True,
    }

    res = predictor.predict_single_movie(sample_input)
    assert "prediction" in res
    assert "success_probability" in res
    assert 0.0 <= res["success_probability"] <= 100.0
    assert 0.0 <= res["unsuccessful_probability"] <= 100.0
    assert abs(res["success_probability"] + res["unsuccessful_probability"] - 100.0) < 0.1
    assert "disclaimer" in res
