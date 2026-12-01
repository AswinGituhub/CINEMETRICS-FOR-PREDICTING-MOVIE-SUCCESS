import json
import os
import numpy as np
import pandas as pd
from typing import Tuple, List, Dict, Any
from pathlib import Path
from model_improvement.src.config import (
    SUCCESS_ROI_THRESHOLD,
    MAJOR_STUDIOS,
)

# Default lists of top keywords and companies (from training set) as fallbacks
DEFAULT_TOP_KEYWORDS = [
    "duringcreditsstinger", "independent film", "woman director", "based on novel", "murder", 
    "aftercreditsstinger", "violence", "dystopia", "sport", "friendship", 
    "revenge", "sex", "sequel", "suspense", "teenager", 
    "love", "police", "biography", "musical", "nudity", 
    "high school", "3d", "suicide", "kidnapping", "family", 
    "based on comic book", "superhero", "drug", "remake", "new york", 
    "wedding", "detective", "escape", "alien", "hospital", 
    "prison", "chase", "death", "investigation", "fbi"
]

DEFAULT_TOP_COMPANIES = [
    "Universal Pictures", "Warner Bros. Pictures", "Columbia Pictures", "Paramount Pictures", 
    "Twentieth Century Fox Film Corporation", "New Line Cinema", "Walt Disney Pictures", 
    "Metro-Goldwyn-Mayer (MGM)", "Touchstone Pictures", "Lionsgate", 
    "Relativity Media", "Columbia Pictures Corporation", "Miramax Films", 
    "DreamWorks SKG", "United Artists", "Dimension Films", 
    "TriStar Pictures", "Focus Features", "Summit Entertainment", 
    "Fox Searchlight Pictures", "Regency Enterprises", "Working Title Films", 
    "Amblin Entertainment", "Village Roadshow Pictures", "Fox 2000 Pictures", 
    "Castle Rock Entertainment", "Warner Bros.", "Hollywood Pictures", 
    "DreamWorks Animation", "The Weinstein Company"
]

ALL_GENRES = [
    "Action", "Adventure", "Animation", "Comedy", "Crime", 
    "Documentary", "Drama", "Family", "Fantasy", "Foreign", 
    "History", "Horror", "Music", "Mystery", "Romance", 
    "Science Fiction", "TV Movie", "Thriller", "War", "Western"
]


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
    filter_valid_financials: bool = True,
    fit_keywords: List[str] = None,
    fit_companies: List[str] = None
) -> pd.DataFrame:
    """
    Process raw movie DataFrame to engineer improved pre-release features and target.
    """
    data = df.copy()

    # Load keyword and company lists
    kws = fit_keywords if fit_keywords is not None else DEFAULT_TOP_KEYWORDS
    comps = fit_companies if fit_companies is not None else DEFAULT_TOP_COMPANIES

    # Filter status if training
    if "status" in data.columns and filter_valid_financials:
        data = data[data["status"] == "Released"].copy()

    # Clean date fields
    data["release_date"] = pd.to_datetime(data["release_date"], errors="coerce")
    
    if filter_valid_financials:
        data = data.dropna(subset=["release_date"]).copy()
        data = data[(data["budget"] >= 100_000) & (data["revenue"] >= 100_000)].copy()

    # Parse JSON fields
    data["parsed_genres"] = data["genres"].apply(safe_json_parse)
    data["parsed_companies"] = data["production_companies"].apply(safe_json_parse)
    data["parsed_keywords"] = data["keywords"].apply(safe_json_parse)
    data["parsed_countries"] = data.get("production_countries", pd.Series([[]]*len(data))).apply(safe_json_parse)
    data["parsed_languages"] = data.get("spoken_languages", pd.Series([[]]*len(data))).apply(safe_json_parse)

    # 1. Primary Genre & Multi-Genre Binary Indicators
    data["primary_genre"] = data["parsed_genres"].apply(
        lambda g_list: g_list[0]["name"] if len(g_list) > 0 and "name" in g_list[0] else "Drama"
    )
    data["num_genres"] = data["parsed_genres"].apply(len)
    
    for g in ALL_GENRES:
        col_name = f"genre_{g.replace(' ', '_')}"
        data[col_name] = data["parsed_genres"].apply(lambda g_list: int(any(x.get("name") == g for x in g_list)))

    # 2. Temporal Features
    data["release_year"] = data["release_date"].dt.year.fillna(2010).astype(int)
    data["release_month"] = data["release_date"].dt.month.fillna(6).astype(int)
    data["release_quarter"] = "Q" + data["release_date"].dt.quarter.fillna(2).astype(int).astype(str)
    data["release_season"] = data["release_month"].apply(get_season)
    data["release_day_of_week"] = data["release_date"].dt.day_name().fillna("Friday")
    data["is_holiday_season"] = data["release_month"].isin([5, 6, 7, 11, 12]).astype(int)
    data["is_weekend_release"] = data["release_day_of_week"].isin(["Friday", "Saturday", "Sunday"]).astype(int)

    # 3. Language features
    orig_lang = data.get("original_language", pd.Series(["en"]*len(data)))
    data["is_english"] = (orig_lang == "en").astype(int)

    # 4. Studio Indicators
    def check_major_studio(comp_list):
        for comp in comp_list:
            comp_name = comp.get("name", "").lower() if isinstance(comp, dict) else ""
            if any(studio.lower() in comp_name for studio in MAJOR_STUDIOS):
                return 1
        return 0
    data["major_studio"] = data["parsed_companies"].apply(check_major_studio)

    # 5. Production company counts & indicators
    data["num_production_companies"] = data["parsed_companies"].apply(len)
    data["log_num_prod_companies"] = np.log1p(data["num_production_companies"])
    
    for comp in comps:
        col_name = f"comp_{comp.replace(' ', '_')}"
        data[col_name] = data["parsed_companies"].apply(lambda comp_list: int(any(x.get("name") == comp for x in comp_list)))

    # 6. Keywords counts & indicators
    data["num_keywords"] = data["parsed_keywords"].apply(len)
    for kw in kws:
        col_name = f"kw_{kw.replace(' ', '_')}"
        data[col_name] = data["parsed_keywords"].apply(lambda kw_list: int(any(x.get("name", "").lower() == kw for x in kw_list)))

    # 7. Production Countries
    data["num_production_countries"] = data["parsed_countries"].apply(len)
    def check_us_prod(country_list):
        for c in country_list:
            if isinstance(c, dict) and (c.get("iso_3166_1") == "US" or "United States" in c.get("name", "")):
                return 1
        return 0
    data["is_us_production"] = data["parsed_countries"].apply(check_us_prod)

    # 8. Spoken Languages
    data["num_spoken_languages"] = data["parsed_languages"].apply(len)

    # 9. Numeric Transformations & Categories
    data["log_budget"] = np.log1p(data["budget"])
    data["runtime"] = data["runtime"].fillna(105.0)
    data["budget_to_runtime"] = data["budget"] / (data["runtime"] + 1)
    data["log_budget_to_runtime"] = np.log1p(data["budget_to_runtime"])
    
    data["budget_category"] = data["budget"].apply(categorize_budget)
    data["runtime_category"] = data["runtime"].apply(categorize_runtime)

    # 10. Historical Target
    if "revenue" in data.columns and filter_valid_financials:
        data["roi"] = data["revenue"] / data["budget"]
        data["success"] = (data["roi"] >= SUCCESS_ROI_THRESHOLD).astype(int)
    else:
        data["roi"] = np.nan
        data["success"] = np.nan

    return data
