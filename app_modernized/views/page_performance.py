import streamlit as st
import json
import pandas as pd
from src.config import METADATA_PATH, FIGURES_DIR
from app_modernized.components.metrics_cards import render_metric_card


def render_performance_page():
    # Hero Title Section
    st.markdown(
        """
        <div style="margin-bottom: 25px;">
            <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                🧪 Model Performance & Evaluation
            </h1>
            <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                Rigorous statistical evaluation of the proposed <b>Random Forest Classifier</b> on the stratified test set (632 movies).
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    if not METADATA_PATH.exists():
        st.error("Model metadata not found. Run model training first!")
        return

    with open(METADATA_PATH, "r") as f:
        metadata = json.load(f)

    metrics = metadata.get("metrics", {})
    cv = metadata.get("cross_validation", {})

    # Key Performance Metrics Row (5 Columns)
    m1, m2, m3, m4, m5 = st.columns(5)
    with m1:
        render_metric_card("Test Accuracy", f"{metrics.get('accuracy', 0.0):.2%}", "Overall Correctness", "#3b82f6", "🎯")
    with m2:
        render_metric_card("Precision", f"{metrics.get('precision', 0.0):.2%}", "Positive Reliability", "#06b6d4", "🔍")
    with m3:
        render_metric_card("Recall (Sens.)", f"{metrics.get('recall', 0.0):.2%}", "Success Sensitivity", "#22c55e", "📈")
    with m4:
        render_metric_card("F1-Score", f"{metrics.get('f1_score', 0.0):.2%}", "Harmonic Mean", "#ec4899", "🧪")
    with m5:
        render_metric_card("ROC-AUC", f"{metrics.get('roc_auc', 0.0):.4f}", "Discrimination Index", "#f59e0b", "📊")

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns(2)

    with col_left:
        # Wrap Confusion Matrix inside a premium card container
        st.markdown(
            """
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    📌 Confusion Matrix
                </h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        cm_img = FIGURES_DIR / "confusion_matrix.png"
        if cm_img.exists():
            st.image(str(cm_img), caption="Test Set Confusion Matrix", use_container_width=True)
        
        cm_dict = metrics.get("confusion_matrix", {})
        
        # Style matrix counts into clean grid elements
        st.markdown(
            f"""
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; font-size: 0.85rem; color: #cbd5e1;">
                    <div style="background: rgba(34, 197, 94, 0.04); border: 1px solid rgba(34, 197, 94, 0.12); border-radius: 6px; padding: 10px;">
                        <span style="color: #10b981; font-weight: bold; display: block; font-size: 0.95rem;">TP: {cm_dict.get('tp', 0)}</span>
                        Correctly predicted successful films.
                    </div>
                    <div style="background: rgba(59, 130, 246, 0.04); border: 1px solid rgba(59, 130, 246, 0.12); border-radius: 6px; padding: 10px;">
                        <span style="color: #3b82f6; font-weight: bold; display: block; font-size: 0.95rem;">TN: {cm_dict.get('tn', 0)}</span>
                        Correctly predicted unsuccessful films.
                    </div>
                    <div style="background: rgba(239, 68, 68, 0.04); border: 1px solid rgba(239, 68, 68, 0.12); border-radius: 6px; padding: 10px;">
                        <span style="color: #ef4444; font-weight: bold; display: block; font-size: 0.95rem;">FP: {cm_dict.get('fp', 0)}</span>
                        Type I Error: Unsuccessful predicted as successful.
                    </div>
                    <div style="background: rgba(245, 158, 11, 0.04); border: 1px solid rgba(245, 158, 11, 0.12); border-radius: 6px; padding: 10px;">
                        <span style="color: #f59e0b; font-weight: bold; display: block; font-size: 0.95rem;">FN: {cm_dict.get('fn', 0)}</span>
                        Type II Error: Successful predicted as unsuccessful.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_right:
        # Wrap ROC Curve inside a premium card container
        st.markdown(
            """
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    📊 ROC Curve & Discrimination
                </h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        roc_img = FIGURES_DIR / "roc_curve.png"
        if roc_img.exists():
            st.image(str(roc_img), caption="Test Set ROC Curve (Receiver Operating Characteristic)", use_container_width=True)
        else:
            st.warning("ROC Curve image not found. Run model training first!")

    st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 10px 0 25px 0;'>", unsafe_allow_html=True)

    # Academic formulations with latex (Minimal dark container)
    st.markdown(
        """
        <h3 style="color: #cbd5e1; font-size: 1.25rem; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
            📐 Academic Formulations & Statistical Metrics
        </h3>
        """,
        unsafe_allow_html=True
    )

    f_col1, f_col2 = st.columns(2)
    with f_col1:
        st.markdown(
            """
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 18px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <h4 style="margin:0 0 10px 0; color:#cbd5e1; font-size:0.95rem; font-family:'Outfit',sans-serif;">Classification Accuracy</h4>
                <p style="color:#9ca3af; font-size:0.82rem; line-height:1.5; margin:0 0 12px 0;">
                    Measures the percentage of total correct predictions (both successful and unsuccessful) out of the entire test dataset sample space.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.latex(r"\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}")

        st.markdown(
            """
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 18px; margin-top:25px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <h4 style="margin:0 0 10px 0; color:#cbd5e1; font-size:0.95rem; font-family:'Outfit',sans-serif;">Classification Precision</h4>
                <p style="color:#9ca3af; font-size:0.82rem; line-height:1.5; margin:0 0 12px 0;">
                    Quantifies the ratio of true positive predictions to all items predicted positive. It represents the probability that a film predicted as successful will actually succeed.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.latex(r"\text{Precision} = \frac{TP}{TP + FP}")

    with f_col2:
        st.markdown(
            """
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 18px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <h4 style="margin:0 0 10px 0; color:#cbd5e1; font-size:0.95rem; font-family:'Outfit',sans-serif;">Classification Recall (Sensitivity)</h4>
                <p style="color:#9ca3af; font-size:0.82rem; line-height:1.5; margin:0 0 12px 0;">
                    Measures the percentage of actual successful movies that were correctly greenlit by the classifier. High recall reduces the occurrence of false negatives.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.latex(r"\text{Recall} = \frac{TP}{TP + FN}")

        st.markdown(
            """
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 18px; margin-top:25px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <h4 style="margin:0 0 10px 0; color:#cbd5e1; font-size:0.95rem; font-family:'Outfit',sans-serif;">F1-Score</h4>
                <p style="color:#9ca3af; font-size:0.82rem; line-height:1.5; margin:0 0 12px 0;">
                    The harmonic mean of Precision and Recall. Essential metric when evaluating models on imbalanced datasets, providing a single balanced benchmark.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.latex(r"\text{F}_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}")
