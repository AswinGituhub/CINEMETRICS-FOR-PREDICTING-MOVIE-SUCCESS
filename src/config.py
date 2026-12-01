import os
from pathlib import Path

# Project Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data Paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "tmdb_5000_movies.csv"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_movies.csv"

# Model Artifact Paths
MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "random_forest_model.joblib"
PIPELINE_PATH = MODELS_DIR / "pipeline.joblib"
METADATA_PATH = MODELS_DIR / "model_metadata.json"

# Figures Output Path
FIGURES_DIR = BASE_DIR / "reports" / "figures"

# Reproducibility
RANDOM_STATE = 42

# Data Leakage & Target Policy
# Revenue / Budget ratio threshold for commercial success (2.0 = gross revenue >= 2x production budget)
SUCCESS_ROI_THRESHOLD = 2.0

# Explicit Data Leakage Audit
TARGET_GENERATION_ONLY_FEATURES = [
    "revenue",
]

EXCLUDED_LEAKAGE_FEATURES = [
    "vote_average",
    "vote_count",
    "popularity",
    "status",
    "tagline",
    "overview",
    "homepage",
    "original_title",
    "title",
    "id",
]

# Allowed Pre-Release Features for Prediction
PRE_RELEASE_FEATURES = [
    "budget",
    "runtime",
    "primary_genre",
    "num_genres",
    "release_year",
    "release_month",
    "release_quarter",
    "release_season",
    "release_day_of_week",
    "is_english",
    "major_studio",
    "num_production_companies",
    "num_keywords",
    "is_us_production",
    "num_production_countries",
    "num_spoken_languages",
    "budget_category",
    "runtime_category",
]

NUMERICAL_FEATURES = [
    "budget",
    "runtime",
    "num_genres",
    "release_year",
    "release_month",
    "num_production_companies",
    "num_keywords",
    "num_production_countries",
    "num_spoken_languages",
]

CATEGORICAL_FEATURES = [
    "primary_genre",
    "release_quarter",
    "release_season",
    "release_day_of_week",
    "budget_category",
    "runtime_category",
]

BINARY_FEATURES = [
    "is_english",
    "major_studio",
    "is_us_production",
]

# Known Major Production Studios
MAJOR_STUDIOS = [
    "Warner Bros",
    "Universal Pictures",
    "Twentieth Century Fox",
    "Paramount Pictures",
    "Walt Disney",
    "Columbia Pictures",
    "Sony Pictures",
    "New Line Cinema",
    "Marvel Studios",
    "Lionsgate",
    "DreamWorks",
    "Metro-Goldwyn-Mayer",
]

# Random Forest Hyperparameter Grid for Tuning
PARAM_GRID = {
    "n_estimators": [100, 200, 300],
    "max_depth": [10, 15, 20, None],
    "min_samples_split": [2, 5, 10],
    "min_samples_leaf": [1, 2, 4],
    "max_features": ["sqrt", "log2"],
}

# Best Baseline Hyperparameters
DEFAULT_RF_PARAMS = {
    "n_estimators": 200,
    "max_depth": 15,
    "min_samples_split": 5,
    "min_samples_leaf": 2,
    "max_features": "sqrt",
    "random_state": RANDOM_STATE,
    "n_jobs": -1,
    "class_weight": "balanced",
}
