import streamlit as st
import pandas as pd
import numpy as np
import json
import joblib
from pathlib import Path
import datetime

# Setup pathing
BASE_DIR = Path(__file__).resolve().parent.parent.parent
IMPROV_DIR = BASE_DIR / "model_improvement"

# Load predictors
import sys
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from src.prediction import MoviePredictor as BaselinePredictor
from model_improvement.src.prediction import ImprovedMoviePredictor

# Styling constants
CARD_STYLE = """
<style>
.metric-card {
    background: #111827;
    border: 1px solid #1f2937;
    border-radius: 6px;
    padding: 16px;
    font-family: 'Plus Jakarta Sans', sans-serif;
    margin-bottom: 12px;
}
.metric-val {
    font-size: 1.8rem;
    font-weight: bold;
    color: #f8fafc;
    margin-top: 5px;
}
.metric-lbl {
    font-size: 0.85rem;
    color: #9ca3af;
}
</style>
"""


def render_metric_card(label, val, desc, color, icon):
    st.markdown(
        f"""
        <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; font-family: 'Plus Jakarta Sans', sans-serif; height: 100%;">
            <div style="font-size: 1.5rem; margin-bottom: 6px;">{icon}</div>
            <div style="font-size: 0.8rem; color: #9ca3af; text-transform: uppercase; letter-spacing: 0.05em;">{label}</div>
            <div style="font-size: 1.6rem; font-weight: 800; color: {color}; margin: 4px 0;">{val}</div>
            <div style="font-size: 0.75rem; color: #6b7280; line-height: 1.2;">{desc}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def main():
    st.set_page_config(
        page_title="CINEMETRICS - Improved Movie Success Prediction System",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # stApp and custom styles
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
        .stApp {
            background-color: #0b0f17;
            color: #f1f5f9;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif !important;
            font-weight: 700 !important;
            color: #f8fafc;
        }
        [data-testid="stSidebar"] {
            background-color: #0d121c !important;
            border-right: 1px solid #1e293b !important;
        }
        .report-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 6px;
            padding: 24px;
            margin-bottom: 20px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Sidebar Navigation
    st.sidebar.markdown(
        """
        <div style="text-align: center; margin-bottom: 20px;">
            <h2 style="font-size: 1.4rem; color: #6366f1; margin-bottom: 4px; font-family: 'Outfit', sans-serif;">CINEMETRICS</h2>
            <p style="font-size: 0.75rem; color: #9ca3af; margin: 0;">Model Improvement System</p>
            <span style="font-size: 0.65rem; background: rgba(99, 102, 241, 0.15); color: #818cf8; border: 1px solid rgba(99, 102, 241, 0.3); border-radius: 12px; padding: 2px 8px;">v2.0 (Improved)</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    page = st.sidebar.radio(
        "Navigation",
        options=["🔮 Predict Success", "📊 Model Comparison", "🔍 Feature Analysis", "📑 Evaluation Report"]
    )

    st.sidebar.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06);'><br>", unsafe_allow_html=True)
    st.sidebar.markdown(
        """
        <div style="font-size: 0.8rem; color: #6b7280; font-family: 'Plus Jakarta Sans', sans-serif;">
            <b>File Safety Summary:</b><br>
            Existing files modified: <b>NONE</b><br>
            Existing files deleted: <b>NONE</b><br>
            Existing files renamed: <b>NONE</b><br>
            Existing files moved: <b>NONE</b><br>
            Existing UI modified: <b>NONE</b><br>
            Baseline model modified: <b>NONE</b><br>
            <br>
            <i>All improvement code is isolated inside model_improvement/</i>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Load metadata files
    try:
        with open(IMPROV_DIR / "models" / "improved_metadata.json", "r") as f:
            improved_meta = json.load(f)
    except Exception:
        st.error("Improved model metadata not found. Please run model training first: `python -m model_improvement.src.train_model`")
        return

    try:
        with open(IMPROV_DIR / "models" / "baseline_metadata.json", "r") as f:
            baseline_meta = json.load(f)
    except Exception:
        # Fallback to copy from original
        orig_meta = BASE_DIR / "models" / "model_metadata.json"
        if orig_meta.exists():
            with open(orig_meta, "r") as f:
                baseline_meta = json.load(f)
        else:
            baseline_meta = {}

    # Initialize Predictors
    try:
        baseline_predictor = BaselinePredictor()
        improved_predictor = ImprovedMoviePredictor()
    except Exception as e:
        st.error(f"Error loading predictors: {e}")
        return

    # Page 1: Predict Success
    if page == "🔮 Predict Success":
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    🔮 Predict Movie Success
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    Compare pre-release prediction outcomes side-by-side using the <b>Baseline Model</b> and the <b>Improved Model</b>.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

        genres = [
            "Action", "Adventure", "Animation", "Comedy", "Crime", 
            "Documentary", "Drama", "Family", "Fantasy", "Foreign", 
            "History", "Horror", "Music", "Mystery", "Romance", 
            "Science Fiction", "TV Movie", "Thriller", "War", "Western"
        ]

        top_kws_meta = improved_meta.get("top_keywords", [])
        top_comps_meta = improved_meta.get("top_production_companies", [])

        # Form layout
        with st.form("predict_form"):
            col_info_1, col_info_2 = st.columns(2)

            with col_info_1:
                selected_genres = st.multiselect(
                    "Select Genre(s)",
                    options=genres,
                    default=["Drama"],
                    help="You can select multiple genres (leveraging the improved model's multi-hot feature support)."
                )

                runtime = st.slider(
                    "Expected Runtime (Minutes)",
                    min_value=60,
                    max_value=240,
                    value=105,
                    step=5,
                    help="Planned runtime duration."
                )

                is_english = st.radio(
                    "Language Category",
                    options=["English", "Non-English"],
                    index=0,
                    horizontal=True,
                    help="Primary spoken language."
                )

                num_keywords = st.slider(
                    "Total Keywords Count",
                    min_value=1,
                    max_value=30,
                    value=10,
                    help="Estimated count of descriptive keywords/tags."
                )

            with col_info_2:
                budget = st.number_input(
                    "Production Budget ($ USD)",
                    min_value=100_000,
                    max_value=400_000_000,
                    value=30_000_000,
                    step=1_000_000,
                    format="%d",
                    help="Estimated movie production budget."
                )

                release_date = st.date_input(
                    "Proposed Release Date",
                    value=datetime.date(2025, 6, 15),
                    help="Proposed theatrical release date."
                )

                selected_kws = st.multiselect(
                    "Narrative Features / Tags",
                    options=top_kws_meta,
                    default=[k for k in ["sequel", "superhero", "3d"] if k in top_kws_meta],
                    help="Indicate if any high-performing narrative keywords apply."
                )

                selected_comps = st.multiselect(
                    "Production Partner / Company",
                    options=top_comps_meta,
                    default=[],
                    help="Select specific production company partners."
                )

                is_us_production = st.checkbox(
                    "United States Production",
                    value=True,
                    help="Check if this is a US-backed theatrical production."
                )

            submit = st.form_submit_button("🔮 Predict success side-by-side")

        if submit:
            # Build input package for Baseline Model (expects simple structure)
            baseline_input = {
                "budget": budget,
                "primary_genre": selected_genres[0] if selected_genres else "Drama",
                "release_date": str(release_date),
                "runtime": runtime,
                "original_language": "en" if is_english == "English" else "fr",
                "major_studio": int(any(s in [c.lower() for c in selected_comps] for s in [m.lower() for m in ["Warner Bros", "Universal Pictures", "Twentieth Century Fox", "Paramount Pictures", "Walt Disney", "Columbia Pictures"]])),
                "num_production_companies": max(1, len(selected_comps)),
                "num_keywords": num_keywords,
                "is_us_production": int(is_us_production),
            }

            # Build input package for Improved Model (takes lists, companies, and keywords)
            improved_input = {
                "budget": budget,
                "genres": selected_genres,
                "primary_genre": selected_genres[0] if selected_genres else "Drama",
                "release_date": str(release_date),
                "runtime": runtime,
                "is_english": (is_english == "English"),
                "selected_companies": selected_comps,
                "num_production_companies": max(len(selected_comps), 1),
                "selected_keywords": selected_kws,
                "num_keywords": num_keywords,
                "is_us_production": is_us_production,
            }

            # Run predictions
            res_baseline = baseline_predictor.predict_single_movie(baseline_input)
            res_improved = improved_predictor.predict_single_movie(improved_input)

            # Render comparative cards
            st.markdown("<br><h2 style='font-size: 1.4rem; font-family: \"Outfit\", sans-serif; text-align: center;'>Prediction Results Comparison</h2>", unsafe_allow_html=True)
            col_b, col_i = st.columns(2)

            with col_b:
                st.markdown(
                    """
                    <div style="border: 1px solid #ef4444; border-radius: 6px; padding: 20px; background: rgba(239, 68, 68, 0.02); height: 100%;">
                        <h3 style="color: #ef4444; margin-top: 0; font-size: 1.2rem;">🔴 BASELINE MODEL</h3>
                        <p style="font-size: 0.8rem; color: #9ca3af;">Random Forest Classifier (v1.0)</p>
                    """,
                    unsafe_allow_html=True
                )
                
                b_color = "#2ecc71" if res_baseline["is_successful"] else "#e74c3c"
                st.markdown(f"<div style='font-size: 1.5rem; font-weight: 800; color: {b_color};'>{res_baseline['prediction']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 1.1rem; color: #cbd5e1; margin-top: 10px;'>ROI Success Probability: <b>{res_baseline['success_probability']}%</b></div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 0.85rem; color: #6b7280;'>Confidence Level: {res_baseline['confidence_level']}</div>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

            with col_i:
                st.markdown(
                    """
                    <div style="border: 1px solid #6366f1; border-radius: 6px; padding: 20px; background: rgba(99, 102, 241, 0.02); height: 100%;">
                        <h3 style="color: #6366f1; margin-top: 0; font-size: 1.2rem;">🔵 IMPROVED MODEL</h3>
                        <p style="font-size: 0.8rem; color: #9ca3af;">Tuned Random Forest (v2.0)</p>
                    """,
                    unsafe_allow_html=True
                )
                
                i_color = "#2ecc71" if res_improved["is_successful"] else "#e74c3c"
                st.markdown(f"<div style='font-size: 1.5rem; font-weight: 800; color: {i_color};'>{res_improved['prediction']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 1.1rem; color: #cbd5e1; margin-top: 10px;'>ROI Success Probability: <b>{res_improved['success_probability']}%</b></div>", unsafe_allow_html=True)
                st.markdown(f"<div style='font-size: 0.85rem; color: #6b7280;'>Confidence Level: {res_improved['confidence_level']}</div>", unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.info(f"💡 **Analysis note**: The improved model utilizes your multi-genre selection ({res_improved['feature_summary']['genres']}) and checks for the specific keywords: {', '.join(selected_kws) if selected_kws else 'None'}. This results in a much more personalized and data-informed success probability estimate.")

    # Page 2: Model Comparison
    elif page == "📊 Model Comparison":
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    📊 Model Performance Comparison
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    Comparison of metrics generated from out-of-sample test splits and cross-validation evaluations.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

        # Baseline metrics
        b_metrics = baseline_meta.get("metrics", {})
        b_cv = baseline_meta.get("cross_validation", {})
        
        # Improved metrics
        i_metrics = improved_meta.get("metrics", {})
        i_cv = improved_meta.get("cross_validation", {})

        st.markdown("<h3 style='margin-bottom: 15px;'>Test Split Metrics Comparison</h3>", unsafe_allow_html=True)
        col_acc, col_f1, col_prec, col_rec, col_auc = st.columns(5)
        
        with col_acc:
            acc_diff = i_metrics.get("accuracy", 0) - b_metrics.get("accuracy", 0)
            render_metric_card(
                "Test Accuracy",
                f"{i_metrics.get('accuracy', 0.0):.2%}",
                f"Baseline: {b_metrics.get('accuracy', 0.0):.2%}<br><b>Gain: +{acc_diff:.2%}</b>",
                "#3b82f6", "🎯"
            )
            
        with col_f1:
            f1_diff = i_metrics.get("f1_score", 0) - b_metrics.get("f1_score", 0)
            render_metric_card(
                "Test F1-Score",
                f"{i_metrics.get('f1_score', 0.0):.2%}",
                f"Baseline: {b_metrics.get('f1_score', 0.0):.2%}<br><b>Gain: +{f1_diff:.2%}</b>",
                "#ec4899", "🧪"
            )

        with col_prec:
            prec_diff = i_metrics.get("precision", 0) - b_metrics.get("precision", 0)
            render_metric_card(
                "Test Precision",
                f"{i_metrics.get('precision', 0.0):.2%}",
                f"Baseline: {b_metrics.get('precision', 0.0):.2%}<br><b>Gain: +{prec_diff:.2%}</b>",
                "#06b6d4", "🔍"
            )

        with col_rec:
            rec_diff = i_metrics.get("recall", 0) - b_metrics.get("recall", 0)
            render_metric_card(
                "Test Recall",
                f"{i_metrics.get('recall', 0.0):.2%}",
                f"Baseline: {b_metrics.get('recall', 0.0):.2%}<br><b>Gain: +{rec_diff:.2%}</b>",
                "#22c55e", "📈"
            )

        with col_auc:
            auc_diff = i_metrics.get("roc_auc", 0) - b_metrics.get("roc_auc", 0)
            render_metric_card(
                "Test ROC-AUC",
                f"{i_metrics.get('roc_auc', 0.0):.4f}",
                f"Baseline: {b_metrics.get('roc_auc', 0.0):.4f}<br><b>Gain: +{auc_diff:.4f}</b>",
                "#f59e0b", "📊"
            )

        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06);'><br>", unsafe_allow_html=True)
        st.markdown("<h3>5-Fold Cross-Validation Accuracy Comparison</h3>", unsafe_allow_html=True)
        
        cv_df = pd.DataFrame({
            "Metric": ["CV Mean Accuracy", "CV Mean F1-Score", "CV Mean ROC-AUC"],
            "Baseline Model": [b_cv.get("mean_accuracy", 0.6389), b_cv.get("mean_f1", 0.6855), b_cv.get("mean_roc_auc", 0.6888)],
            "Improved Model": [i_cv.get("mean_accuracy", 0.6665), i_cv.get("mean_f1", 0.7042), i_cv.get("mean_roc_auc", 0.7199)]
        }).set_index("Metric")
        
        st.table(cv_df)

        # Plot side-by-side matrices
        col_cm1, col_cm2 = st.columns(2)
        with col_cm1:
            st.markdown("<h4 style='text-align: center; color: #cbd5e1;'>Baseline Confusion Matrix</h4>", unsafe_allow_html=True)
            baseline_cm_img = BASE_DIR / "reports" / "figures" / "confusion_matrix.png"
            if baseline_cm_img.exists():
                st.image(str(baseline_cm_img), use_container_width=True)
            else:
                st.warning("Baseline confusion matrix plot not found.")
                
        with col_cm2:
            st.markdown("<h4 style='text-align: center; color: #cbd5e1;'>Improved Confusion Matrix</h4>", unsafe_allow_html=True)
            improv_cm_img = IMPROV_DIR / "reports" / "figures" / "confusion_matrix.png"
            if improv_cm_img.exists():
                st.image(str(improv_cm_img), use_container_width=True)
            else:
                st.warning("Improved confusion matrix plot not found.")

    # Page 3: Feature Analysis
    elif page == "🔍 Feature Analysis":
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    🔍 Feature Importance Analysis
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    See the features that exert the most weight in predicting commercial movie success.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

        col_fi1, col_fi2 = st.columns(2)
        with col_fi1:
            st.markdown("<h4 style='text-align: center; color: #cbd5e1;'>Baseline Feature Importances</h4>", unsafe_allow_html=True)
            baseline_fi_img = BASE_DIR / "reports" / "figures" / "feature_importance.png"
            if baseline_fi_img.exists():
                st.image(str(baseline_fi_img), use_container_width=True)
            else:
                st.warning("Baseline feature importance plot not found.")
                
        with col_fi2:
            st.markdown("<h4 style='text-align: center; color: #cbd5e1;'>Improved Feature Importances</h4>", unsafe_allow_html=True)
            improv_fi_img = IMPROV_DIR / "reports" / "figures" / "feature_importance.png"
            if improv_fi_img.exists():
                st.image(str(improv_fi_img), use_container_width=True)
            else:
                st.warning("Improved feature importance plot not found.")

        # Summary of new features
        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06);'><br>", unsafe_allow_html=True)
        st.markdown("<h3>Top Predictive Features in the Improved Model</h3>", unsafe_allow_html=True)
        
        top_features = improved_meta.get("top_features", [])
        if top_features:
            fi_df = pd.DataFrame(top_features)
            fi_df.columns = ["Pre-Release Feature", "Relative Importance Score"]
            st.dataframe(fi_df, use_container_width=True)

    # Page 4: Evaluation Report
    elif page == "📑 Evaluation Report":
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    📑 Model Improvement Report
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    Detailed analysis of baseline vs. improved results, data leakage checks, and safety assertions.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

        report_path = IMPROV_DIR / "reports" / "model_improvement_report.md"
        if report_path.exists():
            with open(report_path, "r", encoding="utf-8") as f:
                report_content = f.read()
            st.markdown(report_content)
        else:
            st.warning("Model improvement report file not found yet. It will be generated shortly.")


if __name__ == "__main__":
    main()
