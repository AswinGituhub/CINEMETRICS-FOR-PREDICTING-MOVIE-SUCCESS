import json
import numpy as np
import pandas as pd
from typing import Tuple, List
from src.config import (
    SUCCESS_ROI_THRESHOLD,
    MAJOR_STUDIOS,
    PRE_RELEASE_FEATURES,
    TARGET_GENERATION_ONLY_FEATURES,
    EXCLUDED_LEAKAGE_FEATURES,
)


def safe_json_parse(val):
    """Safely parse JSON strings or return empty list."""
    if val is None:
        return []
    if isinstance(val, (list, tuple)):
        return list(val)
    if isinstance(val, (float, int)) and pd.isna(val):
        return []
    if isinstance(val, str):
        val_str = val.strip()
        if not val_str or val_str == "nan":
            return []
        try:
            return json.loads(val_str)
        except Exception:
            return []
    return []


def get_season(month: int) -> str:
    """Map month integer (1-12) to release season."""
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Spring"
    elif month in [6, 7, 8]:
        return "Summer"
    else:
        return "Fall"


def categorize_budget(budget: float) -> str:
    """Categorize budget into industry tiers."""
    if budget < 5_000_000:
        return "Micro/Indie (<$5M)"
    elif budget < 20_000_000:
        return "Low ($5M-$20M)"
    elif budget < 60_000_000:
        return "Mid ($20M-$60M)"
    elif budget < 120_000_000:
        return "High ($60M-$120M)"
    else:
        return "Blockbuster (>$120M)"


def categorize_runtime(runtime: float) -> str:
    """Categorize runtime length."""
    if pd.isna(runtime) or runtime <= 0:
        return "Standard (90-120 min)"
    if runtime < 90:
        return "Short (<90 min)"
    elif runtime <= 120:
        return "Standard (90-120 min)"
    elif runtime <= 150:
        return "Long (120-150 min)"
    else:
        return "Epic (>150 min)"


def extract_features_and_target(
    df: pd.DataFrame, 
    filter_valid_financials: bool = True
) -> pd.DataFrame:
    """
    Process raw movie DataFrame to engineer pre-release features and historical target.
    
    Args:
        df: Raw pandas DataFrame.
        filter_valid_financials: If True, filters out movies with zero budget or zero revenue
                                  (required for training to compute a valid historical ROI target).
                                  Set to False for single-sample user predictions.
                                  
    Returns:
        pd.DataFrame containing engineered pre-release features and target column `success`.
    """
    data = df.copy()

    # Filter status if present
    if "status" in data.columns and filter_valid_financials:
        data = data[data["status"] == "Released"].copy()

    # Clean date fields
    data["release_date"] = pd.to_datetime(data["release_date"], errors="coerce")
    
    # Drop rows without release date during historical processing
    if filter_valid_financials:
        data = data.dropna(subset=["release_date"]).copy()
        data = data[(data["budget"] >= 100_000) & (data["revenue"] >= 100_000)].copy()

    # Parse JSON fields
    data["parsed_genres"] = data["genres"].apply(safe_json_parse)
    data["parsed_companies"] = data["production_companies"].apply(safe_json_parse)
    data["parsed_keywords"] = data["keywords"].apply(safe_json_parse)
    data["parsed_countries"] = data.get("production_countries", pd.Series([[]]*len(data))).apply(safe_json_parse)
    data["parsed_languages"] = data.get("spoken_languages", pd.Series([[]]*len(data))).apply(safe_json_parse)

    # Feature 1: Primary Genre
    data["primary_genre"] = data["parsed_genres"].apply(
        lambda g_list: g_list[0]["name"] if len(g_list) > 0 and "name" in g_list[0] else "Drama"
    )
    
    # Feature 2: Number of Genres
    data["num_genres"] = data["parsed_genres"].apply(len)

    # Feature 3-7: Temporal Features
    data["release_year"] = data["release_date"].dt.year.fillna(2010).astype(int)
    data["release_month"] = data["release_date"].dt.month.fillna(6).astype(int)
    data["release_quarter"] = "Q" + data["release_date"].dt.quarter.fillna(2).astype(int).astype(str)
    data["release_season"] = data["release_month"].apply(get_season)
    data["release_day_of_week"] = data["release_date"].dt.day_name().fillna("Friday")

    # Feature 8: Language features
    orig_lang = data.get("original_language", pd.Series(["en"]*len(data)))
    data["is_english"] = (orig_lang == "en").astype(int)

    # Feature 9: Major Studio Indicator
    def check_major_studio(comp_list):
        for comp in comp_list:
            comp_name = comp.get("name", "").lower() if isinstance(comp, dict) else ""
            if any(studio.lower() in comp_name for studio in MAJOR_STUDIOS):
                return 1
        return 0

    data["major_studio"] = data["parsed_companies"].apply(check_major_studio)

    # Feature 10-14: Counts and Flags
    data["num_production_companies"] = data["parsed_companies"].apply(len)
    data["num_keywords"] = data["parsed_keywords"].apply(len)
    data["num_production_countries"] = data["parsed_countries"].apply(len)
    data["num_spoken_languages"] = data["parsed_languages"].apply(len)
    
    def check_us_prod(country_list):
        for c in country_list:
            if isinstance(c, dict) and (c.get("iso_3166_1") == "US" or "United States" in c.get("name", "")):
                return 1
        return 0
    data["is_us_production"] = data["parsed_countries"].apply(check_us_prod)

    # Feature 15-16: Categorical Bins
    data["budget_category"] = data["budget"].apply(categorize_budget)
    data["runtime"] = data["runtime"].fillna(105.0)
    data["runtime_category"] = data["runtime"].apply(categorize_runtime)

    # Historical Target Label Generation (Pre-release data leakage prevention)
    if "revenue" in data.columns and filter_valid_financials:
        data["roi"] = data["revenue"] / data["budget"]
        data["success"] = (data["roi"] >= SUCCESS_ROI_THRESHOLD).astype(int)
    else:
        # Placeholder if evaluating new raw user input
        data["roi"] = np.nan
        data["success"] = np.nan

    return data


def audit_feature_leakage(data_columns: List[str]) -> Tuple[List[str], List[str]]:
    """
    Audit feature list against data leakage criteria.
    Returns (valid_features, leaked_features).
    """
    valid = [col for col in data_columns if col in PRE_RELEASE_FEATURES]
    leaked = [
        col for col in data_columns 
        if col in TARGET_GENERATION_ONLY_FEATURES or col in EXCLUDED_LEAKAGE_FEATURES
    ]
    return valid, leaked
