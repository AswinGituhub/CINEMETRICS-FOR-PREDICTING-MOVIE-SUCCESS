import pytest
import pandas as pd
from src.config import RAW_DATA_PATH, PROCESSED_DATA_PATH
from src.data_loader import load_raw_data, validate_dataset_schema


def test_raw_dataset_exists_and_loads():
    df = load_raw_data(RAW_DATA_PATH)
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 0
    assert "budget" in df.columns
    assert "revenue" in df.columns
    assert "genres" in df.columns


def test_validate_dataset_schema():
    df = load_raw_data(RAW_DATA_PATH)
    schema_info = validate_dataset_schema(df)
    assert schema_info["num_rows"] > 0
    assert schema_info["num_cols"] >= 7
    assert "budget" in schema_info["columns"]


def test_processed_dataset_integrity():
    if PROCESSED_DATA_PATH.exists():
        df_proc = pd.read_csv(PROCESSED_DATA_PATH)
        assert "success" in df_proc.columns
        assert "primary_genre" in df_proc.columns
        assert "budget" in df_proc.columns
        assert df_proc["success"].isin([0, 1]).all()
