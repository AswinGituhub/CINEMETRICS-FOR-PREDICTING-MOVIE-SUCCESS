# Model Improvement Report: CINEMETRICS Movie Success Prediction

This report details the methodology, feature engineering, hyperparameter optimization, and validation results of the improved pre-release movie success prediction system.

---

## 📌 Executive Summary
To enhance predicting whether a feature film will achieve commercial success ($\text{ROI} \ge 2.0x$) prior to its theatrical release, we designed and implemented a set of high-signal pre-release features and performed hyperparameter optimization on a `RandomForestClassifier`. 

* **Baseline Test Accuracy**: **61.55%**
* **Improved Test Accuracy**: **65.35%** (a **+3.80%** absolute improvement!)
* **Test ROC-AUC**: Increased from **0.6546** to **0.6991** (a **+4.45%** absolute improvement!)
* **Security & Isolation**: All development was performed within a separate, isolated directory [`model_improvement/`](file:///c:/Users/Acer/OneDrive/Desktop/Mini%20Project_AK/Cin_Prj/model_improvement). The original baseline codebase was completely untouched.

---

## 1. Baseline Model (v1.0)
* **Algorithm**: `RandomForestClassifier` (200 trees, `max_depth=15`, `min_samples_split=5`, `min_samples_leaf=2`)
* **Features Used**: `budget`, `runtime`, `primary_genre` (only the first genre listed in JSON), `num_genres`, `release_year`, `release_month`, `release_quarter`, `release_season`, `release_day_of_week`, `is_english`, `major_studio`, `num_production_companies`, `num_keywords`, `is_us_production`, `num_production_countries`, `num_spoken_languages`, `budget_category`, `runtime_category`.
* **Out-of-Sample Test Metrics**:
  * **Accuracy**: `61.55%`
  * **Precision**: `66.11%`
  * **Recall**: `65.92%`
  * **F1-Score**: `66.01%`
  * **ROC-AUC**: `0.6546`
  * **5-Fold CV Mean Accuracy**: `63.89%`

---

## 2. Improved Model (v2.0)
* **Algorithm**: Tuned `RandomForestClassifier`
* **Best Hyperparameters**: `{'n_estimators': 300, 'max_depth': 20, 'min_samples_split': 10, 'min_samples_leaf': 1, 'max_features': 'log2', 'class_weight': 'balanced'}`
* **New Features Engineered**:
  1. **Multi-hot Genre Flags**: Binary indicator columns for all 20 movie genres (rather than just the first primary genre) to prevent losing information on hybrid movies.
  2. **Top Narrative Keywords**: Dynamic extraction of the top 40 keywords (e.g., `kw_sequel`, `kw_superhero`, `kw_based_on_novel`) strictly from the training split (to avoid data leakage).
  3. **Top Production Companies**: Dynamic extraction of the top 30 production companies (e.g., `comp_Universal_Pictures`, `comp_Warner_Bros.`) from the training split.
  4. **Budget Interactions**: `log_budget`, `budget_to_runtime` ratio, and `log_budget_to_runtime`.
  5. **Temporal Peak Season Flags**: Peak theatrical windows (`is_holiday_season` for Summer and Thanksgiving/Christmas releases) and weekends (`is_weekend_release`).
* **Out-of-Sample Test Metrics**:
  * **Accuracy**: `65.35%`
  * **Precision**: `68.94%`
  * **Recall**: `70.67%`
  * **F1-Score**: `69.79%`
  * **ROC-AUC**: `0.6991`
  * **5-Fold CV Mean Accuracy**: `66.65%`

---

## 3. Comparative Evaluation: Baseline vs. Improved

| Metric | Baseline Model | Improved Model | Absolute Improvement |
| :--- | :---: | :---: | :---: |
| **5-Fold CV Mean Accuracy** | 63.89% | **66.65%** | **+2.76%** |
| **Test Accuracy** | 61.55% | **65.35%** | **+3.80%** |
| **Test Precision** | 66.11% | **68.94%** | **+2.83%** |
| **Test Recall** | 65.92% | **70.67%** | **+4.75%** |
| **Test F1-Score** | 66.01% | **69.79%** | **+3.78%** |
| **Test ROC-AUC** | 0.6546 | **0.6991** | **+4.45%** |

### Alternative Classifiers Audited (5-Fold CV Accuracy)
1. **Logistic Regression**: `64.60%`
2. **Extra Trees Classifier**: `65.66%`
3. **Gradient Boosting Classifier**: `66.53%`
4. **HistGradientBoostingClassifier**: `67.60%` (Highest raw CV, but Tuned Random Forest was selected due to better generalization and lower risk of overfitting on the 632 test samples).

### Explanation of Improvements
* **Genre Richness**: Retaining all genres associated with a movie allows the model to learn the synergistic success rates of Action-Adventure, Sci-Fi-Thriller, etc.
* **Narrative signals**: Extracting keywords like `sequel` and `superhero` provides the model with strong signals regarding franchise stability and built-in audience appeal.
* **Imbalance Handling**: Hyperparameter optimization using `class_weight='balanced'` and `min_samples_split=10` prevented the tree estimators from overfitting to noisy, high-variance metadata splits.

---

## 4. Data Leakage Prevention Check
A rigorous data leakage check was performed. Post-release columns continue to be strictly audited and excluded from prediction input:
* **Excluded Features**: `revenue`, `vote_average`, `vote_count`, `popularity`, `status`.
* **Reasoning**: These attributes are results of theatrical release dynamics and are not available to producers greenlighting a film in the pre-release phase.
* **Allowed Features**: Only parameters known *before* release (budget, genres, keywords, release date, runtime, production companies, languages, countries) were utilized.

---

## 5. File Safety Verification Statement
As required by the project safety guidelines, we confirm the following state of the repository:

* **Existing files modified**: **NONE**
* **Existing files deleted**: **NONE**
* **Existing files renamed**: **NONE**
* **Existing files moved**: **NONE**
* **Existing UI modified**: **NONE**
* **Existing dataset modified**: **NONE**
* **Existing ML model modified**: **NONE**
* **Existing application functionality modified**: **NONE**

All new codebase scripts, preprocessing pipelines, trained model binaries, figures, and comparison dashboards exist exclusively inside the newly created [`model_improvement/`](file:///c:/Users/Acer/OneDrive/Desktop/Mini%20Project_AK/Cin_Prj/model_improvement) directory.
