# CINEMETRICS: Movie Success Prediction System

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3+-orange.svg)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/Academic-MSc%20Computer%20Science-green.svg)]()

> **End-to-End Machine Learning Decision-Support System for Pre-Release Commercial Movie Success Prediction**

---

## 📌 Executive Summary

**CINEMETRICS** is an academic MSc Computer Science mini-project that predicts whether a feature film will achieve commercial theatrical success **before release**, using historical movie metadata from the TMDb 5000 Movies dataset.

The system features:
- **Strict Pre-Release Feature Isolation**: Comprehensive data leakage audit excluding post-release attributes (*revenue*, *ratings*, *vote counts*, *popularity*).
- **Defensible Target Definition**: Success defined as $\text{Revenue} \ge 2.0 \times \text{Budget}$ ($\text{ROI} \ge 2.0$), mirroring film industry breakeven standards.
- **Primary Algorithm**: `RandomForestClassifier` with Gini feature importance analysis and 5-Fold Stratified Cross-Validation.
- **Production Pipeline**: Modular Scikit-Learn `ColumnTransformer` preprocessing pipeline with serialized `joblib` artifacts.
- **Interactive Web Dashboard**: Full-featured multi-page Streamlit application providing real-time predictions, probability meters, EDA charts, model performance analysis, and Viva examination support.

---

## 🎯 Research Problem & Solution

### Problem
Film production requires massive upfront capital investment, yet traditional greenlight decisions rely heavily on human intuition and qualitative estimation, creating significant financial risk.

### Solution
CINEMETRICS provides quantitative decision support by training an ensemble Random Forest model on 3,160 historical theatrical releases with valid financial records, mapping pre-release decisions (Budget, Genres, Release Window, Runtime, Major Studio Backing, Production Partners) to commercial success probability.

---

## 🛡️ Data Leakage Audit & Target Formulation

| Attribute Category | Feature | Status | Justification |
| :--- | :--- | :--- | :--- |
| **Historical Target** | `revenue` | **Target-Only** | Used solely to calculate $\text{ROI} = \frac{\text{revenue}}{\text{budget}}$. `success = 1` if $\text{ROI} \ge 2.0$, else `0`. |
| **Excluded (Leakage)** | `vote_average`, `vote_count`, `popularity`, `status` | **EXCLUDED** | Post-release audience ratings and popularity scores occur during/after theatrical run. |
| **Allowed Pre-Release** | `budget`, `primary_genre`, `num_genres`, `release_year`, `release_month`, `release_season`, `release_day_of_week`, `runtime`, `major_studio`, `num_production_companies`, `num_keywords`, `is_english`, `is_us_production` | **ALLOWED** | Decisions and attributes known and finalized prior to theatrical debut. |

---

## 📁 Repository Structure

```
Cin_Prj/
├── app/                        # Streamlit Application
│   ├── main.py                 # Main entry point & page router
│   ├── components/             # UI components (sidebar, metric cards)
│   └── views/                  # Page modules (Dashboard, Predict, Analytics, Performance, Feature Importance, About)
├── data/
│   ├── raw/                    # TMDb 5000 raw dataset (tmdb_5000_movies.csv)
│   └── processed/              # Cleaned dataset with target labels (cleaned_movies.csv)
├── models/                     # Serialized model artifacts & metadata
│   ├── random_forest_model.joblib
│   ├── pipeline.joblib
│   └── model_metadata.json
├── reports/
│   └── figures/                # Saved publication-ready EDA & evaluation plots
├── src/                        # Python Source Modules
│   ├── config.py               # Central paths, hyperparameter grids, feature lists
│   ├── data_loader.py          # Data ingestion & schema validation
│   ├── preprocessing.py       # Scikit-Learn ColumnTransformer pipeline
│   ├── feature_engineering.py  # JSON parsing, target generation, leakage audit
│   ├── train_model.py          # Training, evaluation & artifact serialization CLI
│   ├── evaluate_model.py       # Metrics, confusion matrix & 5-fold CV
│   ├── prediction.py           # Inference service class for single-sample predictions
│   └── visualization.py        # Matplotlib / Seaborn plotting functions
├── tests/                      # Automated Pytest Test Suite
│   ├── test_data.py
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_prediction.py
├── requirements.txt            # Pinned dependencies
├── README.md                   # Project documentation
└── VIVA.md                     # MSc Viva Voce examination Q&A guide
```

---

## 🚀 Setup & Installation Instructions

### 1. Clone or Open Workspace Directory
```bash
cd Cin_Prj
```

### 2. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Automated Test Suite
Verify data validation, preprocessing, model serialization, and prediction modules:
```bash
python -m pytest -v tests/
```

### 4. Execute Model Training Pipeline
Train the Random Forest model, evaluate metrics, and generate serialized artifacts:
```bash
python -m src.train_model
```

### 5. Launch Streamlit Web Application
```bash
streamlit run app/main.py
```
Open your browser at `http://localhost:8501`.


## 📊 Model Evaluation Summary

- **Primary Algorithm**: `RandomForestClassifier` (200 Trees, `class_weight='balanced'`)
- **Train / Test Split**: 80% Train (2,528 samples) / 20% Test (632 samples), Stratified
- **Test Accuracy**: `61.55%`
- **Test Precision**: `66.11%`
- **Test Recall**: `65.92%`
- **Test F1-Score**: `66.01%`
- **Test ROC-AUC**: `0.6546`
- **5-Fold Cross-Validation Accuracy**: `63.89%` (± 0.99%)
- **5-Fold Cross-Validation F1-Score**: `68.55%` (± 0.86%)

### Top 5 Predictive Features
1. **Descriptive Keywords Count (`num_keywords`)**: `0.1150`
2. **Production Budget (`budget`)**: `0.1139`
3. **Release Year (`release_year`)**: `0.1065`
4. **Runtime (`runtime`)**: `0.0877`
5. **Production Companies Count (`num_production_companies`)**: `0.0540`


# CINEMETRICS-FOR-PREDICTING-MOVIE-SUCCESS
CINEMETRICS is a machine learning-based movie success prediction system built with Python, Random Forest and Streamlit. It analyses historical TMDb movie data to predict potential commercial success before a movie's release.
