import json
import joblib
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

from src.config import (
    RAW_DATA_PATH,
    PROCESSED_DATA_PATH,
    MODEL_PATH,
    PIPELINE_PATH,
    METADATA_PATH,
    FIGURES_DIR,
    RANDOM_STATE,
    PRE_RELEASE_FEATURES,
    DEFAULT_RF_PARAMS,
    PARAM_GRID,
)
from src.data_loader import load_raw_data
from src.feature_engineering import extract_features_and_target, audit_feature_leakage
from src.preprocessing import build_preprocessing_pipeline
from src.evaluate_model import evaluate_classifier, compute_cross_validation, extract_feature_importances
from src.visualization import (
    ensure_figures_dir,
    plot_budget_distribution,
    plot_revenue_distribution,
    plot_success_class_distribution,
    plot_success_by_genre,
    plot_success_by_budget_category,
    plot_release_season_trends,
    plot_confusion_matrix,
    plot_feature_importance_bar,
    plot_roc_curve,
)


def run_training_pipeline(perform_tuning: bool = False):
    """
    Complete end-to-end training, evaluation, and serialization workflow.
    """
    print("=" * 70)
    print("CINEMETRICS: Starting Model Training Pipeline")
    print("=" * 70)

    # 1. Load Raw Dataset
    print(f"[1/8] Loading raw dataset from '{RAW_DATA_PATH}'...")
    raw_df = load_raw_data(RAW_DATA_PATH)
    print(f"      Loaded {len(raw_df)} raw records.")

    # 2. Extract Pre-Release Features & Historical Target
    print("[2/8] Extracting pre-release features and generating target label (ROI >= 2.0)...")
    processed_df = extract_features_and_target(raw_df, filter_valid_financials=True)
    print(f"      Filtered to {len(processed_df)} movies with valid financials.")
    
    # Audit Data Leakage
    valid_feats, leaked_feats = audit_feature_leakage(processed_df.columns.tolist())
    print(f"      Data Leakage Audit: Passed {len(valid_feats)} pre-release features.")
    if leaked_feats:
        print(f"      [WARNING] Excluded {len(leaked_feats)} potential leakage columns: {leaked_feats}")

    # Save cleaned dataset
    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    processed_df.to_csv(PROCESSED_DATA_PATH, index=False)
    print(f"      Saved cleaned dataset to '{PROCESSED_DATA_PATH}'.")

    # 3. Train / Test Split
    print("[3/8] Splitting dataset (80% Train, 20% Test, Stratified)...")
    X = processed_df[PRE_RELEASE_FEATURES]
    y = processed_df["success"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y
    )
    print(f"      Train set size: {len(X_train)} samples")
    print(f"      Test set size:  {len(X_test)} samples")
    print(f"      Train Class 1 balance: {y_train.mean():.2%}")
    print(f"      Test Class 1 balance:  {y_test.mean():.2%}")

    # 4. Build & Fit Preprocessing Pipeline
    print("[4/8] Fitting Scikit-Learn preprocessing pipeline...")
    preprocessor = build_preprocessing_pipeline()
    X_train_proc = preprocessor.fit_transform(X_train)
    X_test_proc = preprocessor.transform(X_test)

    # 5. Train Random Forest Classifier
    print("[5/8] Training Random Forest Classifier...")
    if perform_tuning:
        print("      Performing GridSearchCV hyperparameter optimization...")
        rf_base = RandomForestClassifier(random_state=RANDOM_STATE, class_weight="balanced", n_jobs=-1)
        grid_search = GridSearchCV(
            rf_base, PARAM_GRID, cv=3, scoring="f1", n_jobs=-1, verbose=1
        )
        grid_search.fit(X_train_proc, y_train)
        rf_model = grid_search.best_estimator_
        print(f"      Best Hyperparameters: {grid_search.best_params_}")
    else:
        rf_model = RandomForestClassifier(**DEFAULT_RF_PARAMS)
        rf_model.fit(X_train_proc, y_train)

    # 6. Model Evaluation & Cross-Validation
    print("[6/8] Evaluating model performance metrics...")
    metrics = evaluate_classifier(rf_model, X_test_proc, y_test, preprocessor)
    print(f"      Test Accuracy:  {metrics['accuracy']:.4f}")
    print(f"      Test Precision: {metrics['precision']:.4f}")
    print(f"      Test Recall:    {metrics['recall']:.4f}")
    print(f"      Test F1 Score:  {metrics['f1_score']:.4f}")
    print(f"      Test ROC-AUC:   {metrics['roc_auc']:.4f}")

    print("      Computing 5-Fold Cross-Validation...")
    full_pipeline = Pipeline([("preprocessor", preprocessor), ("classifier", rf_model)])
    cv_results = compute_cross_validation(full_pipeline, X, y, cv_folds=5)
    print(f"      5-Fold CV Mean Accuracy: {cv_results['mean_accuracy']:.4f} (+/- {cv_results['std_accuracy']:.4f})")
    print(f"      5-Fold CV Mean F1 Score: {cv_results['mean_f1']:.4f} (+/- {cv_results['std_f1']:.4f})")

    # 7. Extract Feature Importances
    print("[7/8] Calculating Random Forest feature importances...")
    importance_df = extract_feature_importances(rf_model, preprocessor, PRE_RELEASE_FEATURES)
    print("      Top 5 Predictive Features:")
    for idx, row in importance_df.head(5).iterrows():
        print(f"        {idx+1}. {row['clean_feature']}: {row['importance']:.4f}")

    # 8. Save Artifacts & Figures
    print("[8/8] Serializing model artifacts and generating figures...")
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(rf_model, MODEL_PATH)
    joblib.dump(preprocessor, PIPELINE_PATH)

    # Metadata dictionary
    metadata = {
        "model_name": "RandomForestClassifier",
        "random_state": RANDOM_STATE,
        "n_samples_total": len(processed_df),
        "n_samples_train": len(X_train),
        "n_samples_test": len(X_test),
        "historical_success_rate": round(float(y.mean()), 4),
        "metrics": metrics,
        "cross_validation": cv_results,
        "hyperparameters": rf_model.get_params(),
        "top_features": importance_df.head(10)[["clean_feature", "importance"]].to_dict(orient="records"),
        "pre_release_features": PRE_RELEASE_FEATURES,
    }
    with open(METADATA_PATH, "w") as f:
        json.dump(metadata, f, indent=4)

    # Save Figures
    fig_dir = ensure_figures_dir(FIGURES_DIR)
    plot_budget_distribution(processed_df, save_path=fig_dir / "budget_distribution.png")
    plot_revenue_distribution(processed_df, save_path=fig_dir / "revenue_distribution.png")
    plot_success_class_distribution(processed_df, save_path=fig_dir / "success_distribution.png")
    plot_success_by_genre(processed_df, save_path=fig_dir / "success_by_genre.png")
    plot_success_by_budget_category(processed_df, save_path=fig_dir / "success_by_budget.png")
    plot_release_season_trends(processed_df, save_path=fig_dir / "season_trends.png")
    plot_confusion_matrix(metrics["confusion_matrix"], save_path=fig_dir / "confusion_matrix.png")
    plot_feature_importance_bar(importance_df, top_n=15, save_path=fig_dir / "feature_importance.png")
    
    y_prob = rf_model.predict_proba(X_test_proc)[:, 1]
    plot_roc_curve(y_test, y_prob, save_path=fig_dir / "roc_curve.png")

    print(f"      Model saved to '{MODEL_PATH}'")
    print(f"      Pipeline saved to '{PIPELINE_PATH}'")
    print(f"      Metadata saved to '{METADATA_PATH}'")
    print(f"      Figures saved to '{FIGURES_DIR}'")
    print("=" * 70)
    print("Training Pipeline Finished Successfully!")
    print("=" * 70)
    
    return metrics, cv_results


if __name__ == "__main__":
    run_training_pipeline(perform_tuning=False)
