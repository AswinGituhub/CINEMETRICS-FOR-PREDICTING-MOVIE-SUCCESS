import numpy as np
import pandas as pd
from typing import Dict, Any, Tuple
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)
from sklearn.model_selection import cross_val_score, StratifiedKFold
from src.preprocessing import get_feature_names_out


def evaluate_classifier(model, X_test, y_test, preprocessor=None) -> Dict[str, Any]:
    """
    Compute comprehensive evaluation metrics for trained Random Forest classifier.
    
    Args:
        model: Trained classifier or Pipeline.
        X_test: Preprocessed test features.
        y_test: True ground truth labels.
        preprocessor: Fitted ColumnTransformer (optional, for feature names).
        
    Returns:
        Dict containing performance metrics.
    """
    y_pred = model.predict(X_test)
    if hasattr(model, "predict_proba"):
        y_prob = model.predict_proba(X_test)[:, 1]
    else:
        y_prob = y_pred

    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred, zero_division=0)
    rec = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)
    roc_auc = roc_auc_score(y_test, y_prob)

    cm = confusion_matrix(y_test, y_pred)
    tn, fp, fn, tp = cm.ravel()

    report_dict = classification_report(y_test, y_pred, output_dict=True)

    metrics = {
        "accuracy": round(float(acc), 4),
        "precision": round(float(prec), 4),
        "recall": round(float(rec), 4),
        "f1_score": round(float(f1), 4),
        "roc_auc": round(float(roc_auc), 4),
        "confusion_matrix": {
            "tn": int(tn),
            "fp": int(fp),
            "fn": int(fn),
            "tp": int(tp),
        },
        "classification_report": report_dict,
    }

    return metrics


def compute_cross_validation(pipeline, X, y, cv_folds: int = 5) -> Dict[str, Any]:
    """
    Compute Stratified K-Fold Cross-Validation accuracy, f1, and roc_auc scores.
    """
    skf = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=42)
    
    acc_scores = cross_val_score(pipeline, X, y, cv=skf, scoring="accuracy")
    f1_scores = cross_val_score(pipeline, X, y, cv=skf, scoring="f1")
    roc_scores = cross_val_score(pipeline, X, y, cv=skf, scoring="roc_auc")

    cv_results = {
        "cv_folds": cv_folds,
        "mean_accuracy": round(float(np.mean(acc_scores)), 4),
        "std_accuracy": round(float(np.std(acc_scores)), 4),
        "mean_f1": round(float(np.mean(f1_scores)), 4),
        "std_f1": round(float(np.std(f1_scores)), 4),
        "mean_roc_auc": round(float(np.mean(roc_scores)), 4),
        "std_roc_auc": round(float(np.std(roc_scores)), 4),
        "fold_accuracies": [round(float(s), 4) for s in acc_scores],
    }

    return cv_results


def extract_feature_importances(
    rf_model, preprocessor, raw_feature_names=None
) -> pd.DataFrame:
    """
    Extract and map Random Forest feature importances back to readable column names.
    
    Args:
        rf_model: Trained RandomForestClassifier object.
        preprocessor: Fitted ColumnTransformer object.
        raw_feature_names: List of input raw feature names.
        
    Returns:
        pd.DataFrame sorted by importance score (descending).
    """
    if hasattr(rf_model, "feature_importances_"):
        importances = rf_model.feature_importances_
    else:
        raise AttributeError("Provided model does not have 'feature_importances_' attribute.")

    try:
        feature_names = get_feature_names_out(preprocessor)
    except Exception:
        feature_names = [f"feature_{i}" for i in range(len(importances))]

    if len(feature_names) != len(importances):
        feature_names = [f"feature_{i}" for i in range(len(importances))]

    importance_df = pd.DataFrame({
        "feature": feature_names,
        "importance": importances,
    }).sort_values(by="importance", ascending=False).reset_index(drop=True)

    # Clean readable feature labels
    def clean_feature_label(name: str) -> str:
        name = name.replace("num__", "").replace("cat__", "").replace("bin__", "")
        if "_" in name and ("primary_genre_" in name or "release_" in name or "budget_category_" in name or "runtime_category_" in name):
            parts = name.split("_")
            prefix = parts[0].capitalize()
            val = "_".join(parts[1:])
            return f"{prefix}: {val}"
        return name.replace("_", " ").title()

    importance_df["clean_feature"] = importance_df["feature"].apply(clean_feature_label)
    
    return importance_df
