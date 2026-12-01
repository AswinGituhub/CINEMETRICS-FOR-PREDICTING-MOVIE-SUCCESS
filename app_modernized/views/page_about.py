import streamlit as st


def render_about_page():
    # Hero Title Section
    st.markdown(
        """
        <div style="margin-bottom: 25px;">
            <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                ℹ️ About CINEMETRICS
            </h1>
            <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                MSc Computer Science Mini-Project — Machine Learning Decision-Support System
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    # Core details grid at top
    st.markdown(
        """
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; font-family: 'Plus Jakarta Sans', sans-serif; margin-bottom: 25px;">
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; text-align: center;">
                <span style="color: #64748b; font-size: 0.72rem; text-transform: uppercase; font-weight: 700; display: block; margin-bottom: 4px;">Project Title</span>
                <span style="color: #ffffff; font-size: 0.95rem; font-weight: 700; font-family: 'Outfit', sans-serif;">CINEMETRICS Movie Predictor</span>
            </div>
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; text-align: center;">
                <span style="color: #64748b; font-size: 0.72rem; text-transform: uppercase; font-weight: 700; display: block; margin-bottom: 4px;">System Core</span>
                <span style="color: #6366f1; font-size: 0.95rem; font-weight: 700; font-family: 'Outfit', sans-serif;">Pre-release ML Pipeline</span>
            </div>
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 16px; text-align: center;">
                <span style="color: #64748b; font-size: 0.72rem; text-transform: uppercase; font-weight: 700; display: block; margin-bottom: 4px;">Primary Classifier</span>
                <span style="color: #06b6d4; font-size: 0.95rem; font-weight: 700; font-family: 'Outfit', sans-serif;">Random Forest Ensemble</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        # Project Objectives Card
        st.markdown(
            """
            <div class="premium-card" style="height: 100%;">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    🎯 Project Objectives
                </h3>
                <div style="display: flex; flex-direction: column; gap: 14px; font-size: 0.88rem; color: #cbd5e1; line-height: 1.5; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <div style="display: flex; gap: 10px; align-items: flex-start;">
                        <span style="color: #6366f1; font-size: 1rem; margin-top: 1px;">✓</span>
                        <div><strong>Pre-Release Target Scope:</strong> Restricts all features to decisions known before theatrical release, reducing upfront production risk.</div>
                    </div>
                    <div style="display: flex; gap: 10px; align-items: flex-start;">
                        <span style="color: #6366f1; font-size: 1rem; margin-top: 1px;">✓</span>
                        <div><strong>Strict Data Leakage Audit:</strong> Excludes post-release variables (like audience scores, total ratings, post-release popularity indices).</div>
                    </div>
                    <div style="display: flex; gap: 10px; align-items: flex-start;">
                        <span style="color: #6366f1; font-size: 1rem; margin-top: 1px;">✓</span>
                        <div><strong>Clear Target Definition:</strong> Defines commercial success as Worldwide Box Office &ge; 2.0x Production Budget.</div>
                    </div>
                    <div style="display: flex; gap: 10px; align-items: flex-start;">
                        <span style="color: #6366f1; font-size: 1rem; margin-top: 1px;">✓</span>
                        <div><strong>Production Readiness:</strong> Provides Scikit-Learn pipelines, serialized models, unit tests, and a dashboard for viva verification.</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # Technology Stack badges representation
        st.markdown(
            """
            <div class="premium-card">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    🛠️ Technology Stack
                </h3>
                <div style="display: flex; flex-wrap: wrap; gap: 8px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <span style="background: rgba(59, 130, 246, 0.08); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Python 3.12</span>
                    <span style="background: rgba(16, 185, 129, 0.08); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Scikit-Learn</span>
                    <span style="background: rgba(236, 72, 153, 0.08); color: #f472b6; border: 1px solid rgba(236, 72, 153, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Streamlit Dashboard</span>
                    <span style="background: rgba(245, 158, 11, 0.08); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Pandas & NumPy</span>
                    <span style="background: rgba(6, 182, 212, 0.08); color: #22d3ee; border: 1px solid rgba(6, 182, 212, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Matplotlib & Seaborn</span>
                    <span style="background: rgba(99, 102, 241, 0.08); color: #818cf8; border: 1px solid rgba(99, 102, 241, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Joblib</span>
                    <span style="background: rgba(239, 68, 68, 0.08); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.15); padding: 5px 12px; border-radius: 6px; font-size: 0.78rem; font-weight: 600;">Pytest</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        # Research Gap card
        st.markdown(
            """
            <div class="premium-card" style="height: 100%;">
                <h3 style="color: #cbd5e1; font-size: 1.15rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                    📖 Academic Context & Significance
                </h3>
                <div style="font-size: 0.88rem; color: #cbd5e1; line-height: 1.6; font-family: 'Plus Jakarta Sans', sans-serif; display: flex; flex-direction: column; gap: 12px;">
                    <p style="margin: 0;">
                        In commercial film distribution, theatrical investments carry significant risk. Producing studios 
                        must decide on genre, financial scale, co-producers, and release schedules years before 
                        box office revenue begins to accumulate.
                    </p>
                    <p style="margin: 0;">
                        This decision-support system implements a supervised learning solution to predict whether a proposed 
                        concept will successfully achieve breakeven (defined as worldwide gross revenue meeting or exceeding 2.0x 
                        production budget).
                    </p>
                    <p style="margin: 0; padding: 12px; background: rgba(99, 102, 241, 0.04); border-left: 3px solid #6366f1; border-radius: 4px; color: #9ca3af; font-size: 0.82rem;">
                        <strong>Note on Features</strong>: To ensure strict pre-release prediction integrity, all variables derived 
                        after a movie's release (such as user ratings, popularity trends, and reviews) have been entirely excluded.
                    </p>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
