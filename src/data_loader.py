import os
import pandas as pd
from pathlib import Path
from typing import Union
from src.config import RAW_DATA_PATH


def load_raw_data(file_path: Union[str, Path] = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Load raw historical movie dataset from CSV.
    
    Args:
        file_path: Path to raw CSV file.
        
    Returns:
        pd.DataFrame containing historical movie data.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at '{path}'. Please ensure 'tmdb_5000_movies.csv' is placed in '{path.parent}'."
        )

    try:
        df = pd.read_csv(path)
    except Exception as e:
        raise ValueError(f"Failed to read CSV dataset at '{path}': {e}")

    # Validate essential raw columns
    required_cols = [
        "budget", "revenue", "genres", "release_date", 
        "runtime", "production_companies", "keywords"
    ]
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise KeyError(
            f"Raw dataset is missing required columns: {missing_cols}"
        )

    return df


def validate_dataset_schema(df: pd.DataFrame) -> dict:
    """
    Returns summary statistics and schema checks for raw dataset.
    """
    schema_info = {
        "num_rows": len(df),
        "num_cols": len(df.columns),
        "columns": df.columns.tolist(),
        "missing_values": df.isnull().sum().to_dict(),
        "zero_budget_count": int((df["budget"] == 0).sum()) if "budget" in df.columns else 0,
        "zero_revenue_count": int((df["revenue"] == 0).sum()) if "revenue" in df.columns else 0,
    }
    return schema_info
