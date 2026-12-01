import pytest
import pandas as pd
from pathlib import Path

def test_movies_database_integrity():
    # 1. Confirm file exists
    data_path = Path(__file__).resolve().parent.parent / "data" / "movies_database.csv"
    assert data_path.exists(), "Movies database CSV file not found!"

    # Load dataset
    df = pd.read_csv(data_path)

    # 2. Confirm the new dataset contains exactly 130 movie records
    assert len(df) == 130, f"Expected exactly 130 movies, but found {len(df)}!"

    # 3. Confirm there are exactly 100 Best Movies
    best_movies = df[df["category"] == "Best Movie"]
    assert len(best_movies) == 100, f"Expected exactly 100 Best Movies, but found {len(best_movies)}!"
    
    # Check is_best_movie field consistency
    assert (df[df["is_best_movie"] == True]["category"] == "Best Movie").all()
    assert (df[df["is_best_movie"] == False]["category"] == "Simple Movie").all()

    # 4. Confirm there are exactly 30 Simple Movies
    simple_movies = df[df["category"] == "Simple Movie"]
    assert len(simple_movies) == 30, f"Expected exactly 30 Simple Movies, but found {len(simple_movies)}!"

    # 5. Confirm English and non-English movies are represented
    english_movies = df[df["language"] == "English"]
    non_english_movies = df[df["language"] != "English"]
    assert len(english_movies) > 0, "No English movies found!"
    assert len(non_english_movies) > 0, "No Non-English movies found!"
    
    # Verify languages listed include multiple expected ones
    languages = set(df["language"].unique())
    expected_sample_langs = {"English", "Hindi", "Tamil", "Malayalam", "Telugu", "Korean", "Japanese", "French", "Spanish", "Italian", "German"}
    found_langs = expected_sample_langs.intersection(languages)
    assert len(found_langs) >= 5, f"Expected a rich set of languages, found: {languages}"

    # 6. Verify all required fields are present
    required_cols = [
        "movie_id", "title", "original_title", "year", "language", 
        "country", "genre", "rating", "category", "description", 
        "director", "cast", "runtime", "is_best_movie"
    ]
    for col in required_cols:
        assert col in df.columns, f"Required column '{col}' is missing from the dataset!"
        # Check no nulls in required columns
        assert df[col].isnull().sum() == 0, f"Column '{col}' contains null values!"

    # 7. Check data types are consistent
    assert df["movie_id"].dtype in ["int64", "int32"]
    assert df["year"].dtype in ["int64", "int32"]
    assert df["rating"].dtype in ["float64", "float32", "int64"]
    assert df["runtime"].dtype in ["int64", "int32"]
    assert df["is_best_movie"].dtype in ["bool", "int64", "int32"]  # pandas may read bools as int/bool depending on version
