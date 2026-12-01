import os
from pathlib import Path

# Project Base Directory (c:\Users\Acer\OneDrive\Desktop\Mini Project_AK\Cin_Prj)
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# New separate directory path
IMPROV_DIR = BASE_DIR / "model_improvement"

# Data Paths
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "tmdb_5000_movies.csv"
PROCESSED_DATA_PATH = IMPROV_DIR / "data" / "cleaned_movies.csv"

# Model Artifact Paths
MODELS_DIR = IMPROV_DIR / "models"
MODEL_PATH = MODELS_DIR / "improved_model.joblib"
PIPELINE_PATH = MODELS_DIR / "improved_pipeline.joblib"
METADATA_PATH = MODELS_DIR / "improved_metadata.json"
BASELINE_METADATA_PATH = MODELS_DIR / "baseline_metadata.json"

# Figures Output Path
FIGURES_DIR = IMPROV_DIR / "reports" / "figures"

# Reproducibility
RANDOM_STATE = 42

# Data Leakage & Target Policy
SUCCESS_ROI_THRESHOLD = 2.0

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

# Major Production Studios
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
