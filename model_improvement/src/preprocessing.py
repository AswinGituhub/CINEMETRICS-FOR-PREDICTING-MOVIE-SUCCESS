import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


def build_preprocessing_pipeline(
    numerical_features: list,
    categorical_features: list,
    binary_features: list
) -> ColumnTransformer:
    """
    Construct ColumnTransformer preprocessing pipeline.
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
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features),
            ("bin", binary_transformer, binary_features),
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
