import streamlit as st
import pandas as pd
import datetime
import io
import matplotlib.pyplot as plt
import seaborn as sns
from src.config import PROCESSED_DATA_PATH, FIGURES_DIR
from src.data_loader import load_raw_data
from src.visualization import (
    plot_budget_distribution,
    plot_revenue_distribution,
    plot_success_by_genre,
    plot_success_by_budget_category,
    plot_release_season_trends,
)
from app_modernized.components.metrics_cards import render_metric_card
from app_modernized.components.pdf_generator import generate_analytics_pdf


def render_analytics_page():
    if not PROCESSED_DATA_PATH.exists():
        st.error("Processed dataset not found. Run model training first!")
        return

    df = pd.read_csv(PROCESSED_DATA_PATH)

    # Pre-generate figures so they are ready for the PDF download button in the header
    plt.style.use("dark_background")
    sns.set_theme(
        style="darkgrid",
        rc={
            "figure.facecolor": "#0b0f17",
            "axes.facecolor": "#111827",
            "axes.edgecolor": "#1f2937",
            "grid.color": "#1f2937",
            "text.color": "#f9fafb",
            "axes.labelcolor": "#9ca3af",
            "xtick.color": "#9ca3af",
            "ytick.color": "#9ca3af",
            "axes.titlesize": 11,
            "axes.titleweight": "bold",
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
        }
    )

    fig1 = plot_budget_distribution(df)
    fig1.patch.set_facecolor('#0b0f17')
    fig1.axes[0].set_facecolor('#111827')

    fig2 = plot_revenue_distribution(df)
    fig2.patch.set_facecolor('#0b0f17')
    fig2.axes[0].set_facecolor('#111827')

    fig3 = plot_success_by_genre(df)
    fig3.patch.set_facecolor('#0b0f17')
    fig3.axes[0].set_facecolor('#111827')

    fig4 = plot_success_by_budget_category(df)
    fig4.patch.set_facecolor('#0b0f17')
    fig4.axes[0].set_facecolor('#111827')

    fig5 = plot_release_season_trends(df)
    fig5.patch.set_facecolor('#0b0f17')
    fig5.axes[0].set_facecolor('#111827')

    # Hero Title Section & PDF Generation Button in header
    col_title, col_pdf = st.columns([3, 1])
    with col_title:
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    📊 Movie Data Analytics & EDA
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    Exploratory Data Analysis of the historical TMDb dataset used to train the Random Forest Classifier.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_pdf:
        try:
            plot_buffers = []
            for fig in [fig1, fig2, fig3, fig4, fig5]:
                buf = io.BytesIO()
                fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor='#0b0f17')
                buf.seek(0)
                plot_buffers.append(buf)
                
            summary_metrics = {
                "total_movies": len(df),
                "success_rate": df['success'].mean(),
                "avg_budget": df['budget'].mean() / 1e6,
                "avg_revenue": df['revenue'].mean() / 1e6
            }
            
            pdf_data = generate_analytics_pdf(summary_metrics, plot_buffers)
            st.markdown("<div style='padding-top: 15px;'>", unsafe_allow_html=True)
            st.download_button(
                label="📄 Generate PDF Report",
                data=pdf_data,
                file_name=f"cinemetrics_analytics_{datetime.date.today()}.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="analytics_pdf_download_btn"
            )
            st.markdown("</div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Failed to generate PDF: {e}")

    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    # High-level Dataset Summary Metrics Cards
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric_card("Total Movies", f"{len(df):,}", "Dataset Sample Count", "#3b82f6", "🎬")
    with c2:
        render_metric_card("Historical Success Rate", f"{df['success'].mean():.1%}", "ROI ≥ 2.0x Proportion", "#22c55e", "📈")
    with c3:
        render_metric_card("Avg Budget", f"${df['budget'].mean()/1e6:.1f}M", "Pre-Release Capital", "#f59e0b", "💰")
    with c4:
        render_metric_card("Avg Revenue", f"${df['revenue'].mean()/1e6:.1f}M", "Worldwide Box Office", "#ec4899", "🌍")

    st.markdown("<br>", unsafe_allow_html=True)

    # Tabs for Visualizations
    st.markdown(
        """
        <h3 style="color: #cbd5e1; font-size: 1.2rem; margin: 6px 0; font-family: 'Outfit', sans-serif;">
            📈 Financial Distributions & Success Rates
        </h3>
        """,
        unsafe_allow_html=True
    )
    st.markdown("<br>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["💰 Budget & Revenue", "🎭 Genre Analysis", "🗓️ Seasonal & Budget Tiers"])

    with tab1:
        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            st.pyplot(fig1)
        with col_b:
            st.pyplot(fig2)

    with tab2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.pyplot(fig3)
        st.markdown(
            """
            <div style="background-color: rgba(99, 102, 241, 0.04); border: 1px solid #1f2937; border-radius: 6px; padding: 12px 16px; margin-top: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <p style="margin: 0; font-size: 0.82rem; color: #9ca3af; line-height: 1.45;">
                    💡 <strong>Key Analytics Insight</strong>: Animation, Family, Adventure, and Sci-Fi genres historically exhibit higher commercial success rates than Drama or Thriller.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tab3:
        st.markdown("<br>", unsafe_allow_html=True)
        col_c, col_d = st.columns(2)
        with col_c:
            st.pyplot(fig4)
        with col_d:
            st.pyplot(fig5)

    st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0 25px 0;'>", unsafe_allow_html=True)
    
    st.markdown(
        """
        <h3 style="color: #cbd5e1; font-size: 1.2rem; margin-bottom: 12px; font-family: 'Outfit', sans-serif;">
            🔍 Dataset Data Table Sample
        </h3>
        """,
        unsafe_allow_html=True
    )
    
    # Simple dataframe table
    st.dataframe(
        df[["primary_genre", "budget", "revenue", "release_year", "release_season", "runtime", "success"]].head(50),
        use_container_width=True
    )
