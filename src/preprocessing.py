import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from src.config import NUMERICAL_FEATURES, CATEGORICAL_FEATURES, BINARY_FEATURES


def build_preprocessing_pipeline() -> ColumnTransformer:
    """
    Construct Scikit-Learn ColumnTransformer for numerical, categorical, and binary features.
    
    Returns:
        ColumnTransformer pipeline object.
    """
    numerical_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])

    binary_transformer = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, NUMERICAL_FEATURES),
            ("cat", categorical_transformer, CATEGORICAL_FEATURES),
            ("bin", binary_transformer, BINARY_FEATURES),
        ],
        remainder="drop"
    )

    return preprocessor


def get_feature_names_out(preprocessor: ColumnTransformer) -> list:
    """
    Extract readable feature names after OneHot encoding from fitted ColumnTransformer.
    """
    output_features = []
    
    for name, trans, cols in preprocessor.transformers_:
        if name == "num":
            output_features.extend(cols)
        elif name == "cat":
            onehot_step = trans.named_steps["onehot"]
            cat_feature_names = onehot_step.get_feature_names_out(cols)
            output_features.extend(cat_feature_names)
        elif name == "bin":
            output_features.extend(cols)
            
    return output_features
