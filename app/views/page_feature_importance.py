import streamlit as st
import json
import pandas as pd
from src.config import METADATA_PATH, FIGURES_DIR


def render_feature_importance_page():
    # Hero Title Section
    st.markdown(
        """
        <div style="margin-bottom: 25px;">
            <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                🌲 Feature Importance Analysis
            </h1>
            <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                Analysis of feature importances derived from Gini impurity reduction across all 200 decision trees in the trained <b>Random Forest Classifier</b>.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    if not METADATA_PATH.exists():
        st.error("Model metadata missing. Run model training first!")
        return

    with open(METADATA_PATH, "r") as f:
        metadata = json.load(f)

    top_features = metadata.get("top_features", [])

    col_plot, col_info = st.columns([3, 2])

    with col_plot:
        st.markdown(
            """
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    📊 Top Influential Predictive Features
                </h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        fi_img = FIGURES_DIR / "feature_importance.png"
        if fi_img.exists():
            st.image(str(fi_img), caption="Random Forest Feature Importance Bar Plot", use_container_width=True)
        else:
            st.warning("Feature importance plot missing.")

    with col_info:
        st.markdown(
            """
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    🏆 Ranked Feature Importance Table
                </h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        if top_features:
            table_rows = ""
            max_score = top_features[0]["importance"] if len(top_features) > 0 else 1.0
            
            for idx, feat_dict in enumerate(top_features):
                feature = feat_dict["clean_feature"]
                score = feat_dict["importance"]
                percentage = (score / max_score) * 100
                readable_feature = feature.replace('_', ' ').title()
                
                table_rows += f"""<tr style="border-bottom: 1px solid rgba(255, 255, 255, 0.05); font-family: 'Plus Jakarta Sans', sans-serif;">
<td style="padding: 10px 12px; font-weight: 600; color: #f8fafc; font-size: 0.82rem;">
<span style="color: #6366f1; margin-right: 4px;">#{idx+1}</span> {readable_feature}
</td>
<td style="padding: 10px 12px; font-family: monospace; font-weight: bold; color: #06b6d4; font-size: 0.85rem; width: 85px;">
{score:.4f}
</td>
<td style="padding: 10px 12px; width: 100px;">
<div style="background: rgba(255, 255, 255, 0.03); height: 6px; border-radius: 3px; overflow: hidden; width: 100%;">
<div style="background: #6366f1; height: 100%; width: {percentage}%; border-radius: 3px;"></div>
</div>
</td>
</tr>"""
                
            html_table = f"""<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; overflow: hidden; max-height: 480px; overflow-y: auto;">
<table style="width: 100%; border-collapse: collapse; text-align: left;">
<thead>
<tr style="background: rgba(255, 255, 255, 0.02); border-bottom: 1px solid #1f2937; position: sticky; top: 0; z-index: 10;">
<th style="padding: 10px 12px; color: #cbd5e1; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.8px; font-weight: 700;">Feature</th>
<th style="padding: 10px 12px; color: #cbd5e1; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.8px; font-weight: 700;">Score</th>
<th style="padding: 10px 12px; color: #cbd5e1; font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.8px; font-weight: 700;">Visual</th>
</tr>
</thead>
<tbody>
{table_rows}
</tbody>
</table>
</div>"""
            st.markdown(html_table.replace("\n", ""), unsafe_allow_html=True)
        else:
            st.info("Train model to view features.")

    st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0 25px 0;'>", unsafe_allow_html=True)
    
    st.markdown(
        """
        <h3 style="color: #cbd5e1; font-size: 1.2rem; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
            💡 Academic Interpretation & Risk Guidance
        </h3>
        """,
        unsafe_allow_html=True
    )
    
    # Styled grid containing takeaways and cautions
    st.markdown(
        """<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; font-family: 'Plus Jakarta Sans', sans-serif; line-height: 1.55;">
<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 22px;">
<h4 style="color: #818cf8; margin-top: 0; font-size: 1rem; font-family: 'Outfit', sans-serif; font-weight: 600; display: flex; align-items: center; gap: 8px;">
<span style="font-size: 1.25rem;">💡</span> Key Model Takeaways
</h4>
<ul style="margin: 10px 0 0 0; padding-left: 20px; font-size: 0.88rem; color: #cbd5e1; display: flex; flex-direction: column; gap: 10px;">
<li><strong>Narrative Scope (Keywords):</strong> Keyword richness indicates well-defined concepts, which helps model prediction.</li>
<li><strong>Production Budget:</strong> Financial scale remains a primary split feature due to its role in box office threshold and marketing capacity.</li>
<li><strong>Seasonal Windows:</strong> Movie release seasons (Summer and Winter) heavily dictate target ROI potential due to shifting consumer behaviors.</li>
<li><strong>Runtime:</strong> Length limits daily cinema showings and audience attention span.</li>
</ul>
</div>
<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 22px;">
<h4 style="color: #fbbf24; margin-top: 0; font-size: 1rem; font-family: 'Outfit', sans-serif; font-weight: 600; display: flex; align-items: center; gap: 8px;">
<span style="font-size: 1.25rem;">⚠️</span> Correlation vs. Causation
</h4>
<p style="margin: 10px 0 0 0; font-size: 0.88rem; color: #cbd5e1;">
Feature importance scores indicate <strong>predictive utility</strong> within the Random Forest model, <strong>not direct cause-and-effect</strong>. 
</p>
<p style="margin: 10px 0 0 0; font-size: 0.88rem; color: #cbd5e1;">
For example, increasing a movie budget does not guarantee commercial success; rather, higher-budget movies historically possess different marketing distributions and wide-release access.
</p>
</div>
</div>""".replace("\n", ""),
        unsafe_allow_html=True
    )
