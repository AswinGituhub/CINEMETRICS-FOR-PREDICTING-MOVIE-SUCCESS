import pytest
import pandas as pd
from src.feature_engineering import (
    safe_json_parse,
    get_season,
    categorize_budget,
    categorize_runtime,
    extract_features_and_target,
    audit_feature_leakage,
)
from src.preprocessing import build_preprocessing_pipeline, get_feature_names_out
from src.config import PRE_RELEASE_FEATURES


def test_json_parse():
    json_str = '[{"id": 28, "name": "Action"}]'
    parsed = safe_json_parse(json_str)
    assert isinstance(parsed, list)
    assert len(parsed) == 1
    assert parsed[0]["name"] == "Action"


def test_seasonal_categorization():
    assert get_season(12) == "Winter"
    assert get_season(7) == "Summer"
    assert get_season(4) == "Spring"
    assert get_season(10) == "Fall"


def test_budget_runtime_categories():
    assert categorize_budget(2_000_000) == "Micro/Indie (<$5M)"
    assert categorize_budget(150_000_000) == "Blockbuster (>$120M)"
    assert categorize_runtime(80) == "Short (<90 min)"
    assert categorize_runtime(130) == "Long (120-150 min)"


def test_leakage_audit():
    sample_cols = PRE_RELEASE_FEATURES + ["revenue", "vote_average"]
    valid, leaked = audit_feature_leakage(sample_cols)
    assert "revenue" in leaked
    assert "vote_average" in leaked
    assert "budget" in valid
    assert "primary_genre" in valid


def test_preprocessing_pipeline_fit_transform():
    raw_df = pd.DataFrame([{
        "budget": 50_000_000,
        "revenue": 150_000_000,
        "genres": '[{"name": "Action"}]',
        "release_date": "2024-05-10",
        "runtime": 120,
        "production_companies": '[{"name": "Warner Bros"}]',
        "keywords": '[{"name": "hero"}]',
        "original_language": "en",
        "status": "Released",
    }])
    proc_df = extract_features_and_target(raw_df, filter_valid_financials=True)
    X = proc_df[PRE_RELEASE_FEATURES]
    
    pipeline = build_preprocessing_pipeline()
    X_trans = pipeline.fit_transform(X)
    assert X_trans.shape[0] == 1
    assert X_trans.shape[1] > 10
    
    out_features = get_feature_names_out(pipeline)
    assert len(out_features) == X_trans.shape[1]
