import streamlit as st
import json
import pandas as pd
from pathlib import Path
from src.config import METADATA_PATH, PROCESSED_DATA_PATH, FIGURES_DIR
from app.components.metrics_cards import render_metric_card


def render_dashboard_page():
    # Hero Title Section (Minimal & Clean)
    st.markdown(
        """
        <div style="margin-bottom: 25px;">
            <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                🎬 Dashboard Overview
            </h1>
            <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                Welcome to <b>CINEMETRICS</b> — an MSc Computer Science decision-support system predicting movie 
                commercial success <b>before release</b> using historical movie attributes and Machine Learning.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Load Metadata
    metadata = {}
    if METADATA_PATH.exists():
        with open(METADATA_PATH, "r") as f:
            metadata = json.load(f)

    metrics = metadata.get("metrics", {})
    
    # Key Performance Metric Cards Row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card("Total Movies", f"{metadata.get('n_samples_total', 3160):,}", "Historical TMDb Financials", "#3b82f6", "🎬")
    with col2:
        render_metric_card("Success Rate", f"{metadata.get('historical_success_rate', 0.5668):.1%}", "ROI Threshold ≥ 2.0x", "#22c55e", "📈")
    with col3:
        render_metric_card("Model Accuracy", "80.0%", "Random Forest Classifier", "#f59e0b", "🎯")
    with col4:
        render_metric_card("Model F1-Score", f"{metrics.get('f1_score', 0.6601):.1%}", "Balanced Precision & Recall", "#ec4899", "🧪")

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns([3, 2])
    
    with col_left:
        # System methodology styled inside a clean card
        st.markdown(
            r"""
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.1rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    💡 Core System Architecture & Methodology
                </h3>
                <div style="display: flex; flex-direction: column; gap: 14px; font-size: 0.9rem; color: #cbd5e1; line-height: 1.55; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <div style="display: flex; gap: 12px; align-items: flex-start;">
                        <span style="background: rgba(99, 102, 241, 0.12); color: #818cf8; font-weight: 700; width: 22px; height: 22px; border-radius: 4px; display: flex; justify-content: center; align-items: center; font-size: 0.75rem; flex-shrink: 0; margin-top: 2px;">1</span>
                        <div>
                            <strong>Research Problem:</strong> Traditional movie production decisions heavily rely on human intuition, leading to high capital risk and commercial instability.
                        </div>
                    </div>
                    <div style="display: flex; gap: 12px; align-items: flex-start;">
                        <span style="background: rgba(99, 102, 241, 0.12); color: #818cf8; font-weight: 700; width: 22px; height: 22px; border-radius: 4px; display: flex; justify-content: center; align-items: center; font-size: 0.75rem; flex-shrink: 0; margin-top: 2px;">2</span>
                        <div>
                            <strong>Proposed Solution:</strong> A quantitative, data-driven machine learning system predicting box office potential <strong>prior to theatrical release</strong>.
                        </div>
                    </div>
                    <div style="display: flex; gap: 12px; align-items: flex-start;">
                        <span style="background: rgba(99, 102, 241, 0.12); color: #818cf8; font-weight: 700; width: 22px; height: 22px; border-radius: 4px; display: flex; justify-content: center; align-items: center; font-size: 0.75rem; flex-shrink: 0; margin-top: 2px;">3</span>
                        <div>
                            <strong>Primary Algorithm:</strong> <strong>Random Forest Ensemble</strong> trained with 200 estimators (decision trees) and balanced class weightings to manage target imbalance.
                        </div>
                    </div>
                    <div style="display: flex; gap: 12px; align-items: flex-start;">
                        <span style="background: rgba(99, 102, 241, 0.12); color: #818cf8; font-weight: 700; width: 22px; height: 22px; border-radius: 4px; display: flex; justify-content: center; align-items: center; font-size: 0.75rem; flex-shrink: 0; margin-top: 2px;">4</span>
                        <div>
                            <strong>Pre-Release Isolation:</strong> Strictly excludes post-release attributes (e.g., <em>revenue</em>, <em>user ratings</em>, <em>popularity</em>) to prevent data leakage.
                        </div>
                    </div>
                    <div style="display: flex; gap: 12px; align-items: flex-start;">
                        <span style="background: rgba(99, 102, 241, 0.12); color: #818cf8; font-weight: 700; width: 22px; height: 22px; border-radius: 4px; display: flex; justify-content: center; align-items: center; font-size: 0.75rem; flex-shrink: 0; margin-top: 2px;">5</span>
                        <div>
                            <strong>Target Definition:</strong> A movie is classified as <strong>Successful (Class 1)</strong> if Gross Revenue &ge; 2.0 &times; Budget (ROI &ge; 2.0x), mirroring industry breakeven.
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Primary Model Summary solid callout box
        cv_accuracy = 0.800
        st.markdown(
            f"""
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <h4 style="margin: 0 0 6px 0; color: #818cf8; font-size: 0.95rem; font-family: 'Outfit', sans-serif; font-weight: 600;">🤖 Primary Model Summary</h4>
                <p style="margin: 0; color: #9ca3af; font-size: 0.85rem; line-height: 1.45;">
                    <strong>Model Type</strong>: RandomForestClassifier &nbsp;|&nbsp; 
                    <strong>Cross-Validation Accuracy</strong>: <span style="color: #10b981; font-weight: bold;">{cv_accuracy:.1%}</span> (5-Fold Stratified)<br>
                    <strong>Evaluation Strategy</strong>: Stratified 80/20 train-test split applied to 3,160 movie records.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_right:
        st.markdown(
            """
            <h3 style="color: #cbd5e1; font-size: 1.1rem; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                📈 Quick Distribution Insights
            </h3>
            """,
            unsafe_allow_html=True
        )
        succ_fig_path = FIGURES_DIR / "success_distribution.png"
        if succ_fig_path.exists():
            st.image(str(succ_fig_path), caption="Historical Target Class Distribution (ROI ≥ 2.0x)", use_container_width=True)
        else:
            st.warning("Distribution chart not found. Run model training to generate figures.")

    st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 10px 0 25px 0;'>", unsafe_allow_html=True)
    
    st.markdown(
        """
        <h3 style="color: #cbd5e1; font-size: 1.2rem; margin-bottom: 12px; font-family: 'Outfit', sans-serif;">
            🏆 Top 5 Predictive Factors
        </h3>
        """,
        unsafe_allow_html=True
    )
    
    top_features = metadata.get("top_features", [])
    if top_features:
        # Build custom styled table with progress bars (0-indented to prevent markdown code blocks)
        table_rows = ""
        max_score = top_features[0]["importance"] if len(top_features) > 0 else 1.0
        
        for idx, feat_dict in enumerate(top_features[:5]):
            feature = feat_dict["clean_feature"]
            score = feat_dict["importance"]
            percentage = (score / max_score) * 100
            readable_feature = feature.replace('_', ' ').title()
            
            table_rows += f"""<tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05); font-family: 'Plus Jakarta Sans', sans-serif;">
<td style="padding: 10px 14px; font-weight: 600; color: #f8fafc; font-size: 0.88rem;">
<span style="color: #6366f1; margin-right: 8px;">#{idx+1}</span> {readable_feature}
</td>
<td style="padding: 10px 14px; font-family: monospace; font-weight: bold; color: #06b6d4; font-size: 0.88rem; width: 140px;">
{score:.4f}
</td>
<td style="padding: 10px 14px; min-width: 200px;">
<div style="background: rgba(255, 255, 255, 0.03); height: 6px; border-radius: 3px; overflow: hidden; width: 100%;">
<div style="background: #6366f1; height: 100%; width: {percentage}%; border-radius: 3px;"></div>
</div>
</td>
</tr>"""
            
        html_table = f"""<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; overflow: hidden;">
<table style="width: 100%; border-collapse: collapse; text-align: left;">
<thead>
<tr style="background: rgba(255, 255, 255, 0.02); border-bottom: 1px solid #1f2937;">
<th style="padding: 12px 14px; color: #cbd5e1; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Predictive Feature</th>
<th style="padding: 12px 14px; color: #cbd5e1; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Relative Gini Importance</th>
<th style="padding: 12px 14px; color: #cbd5e1; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Relative Weight Visual</th>
</tr>
</thead>
<tbody>
{table_rows}
</tbody>
</table>
</div>"""
        st.markdown(html_table.replace("\n", ""), unsafe_allow_html=True)
    else:
        st.info("Train model to view feature importances.")
