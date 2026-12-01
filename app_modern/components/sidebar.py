import streamlit as st


def render_sidebar():
    """Render a professional, visually stunning sidebar header and navigation info."""
    st.sidebar.markdown(
        """
        <div style="text-align: center; padding: 20px 0 10px 0;">
            <div style="display: inline-block; background: linear-gradient(135deg, #6366f1 0%, #06b6d4 100%); padding: 12px; border-radius: 12px; margin-bottom: 12px; box-shadow: 0 8px 16px rgba(99, 102, 241, 0.25);">
                <span style="font-size: 2rem; line-height: 1;">🎬</span>
            </div>
            <h2 style="color: #f8fafc; margin: 0; font-family: 'Outfit', sans-serif; font-size: 1.6rem; letter-spacing: -0.5px;">CINEMETRICS</h2>
            <p style="color: #64748b; font-size: 0.85rem; margin: 4px 0 10px 0; font-family: 'Plus Jakarta Sans', sans-serif;">Movie Success Prediction System</p>
            <span style="background-color: rgba(99, 102, 241, 0.1); color: #818cf8; padding: 5px 12px; border-radius: 20px; font-size: 0.72rem; font-weight: 600; border: 1px solid rgba(99, 102, 241, 0.2); letter-spacing: 0.3px;">
                MSc Computer Science Project
            </span>
        </div>
        <hr style="border: 0; height: 1px; background: linear-gradient(to right, transparent, #1e293b, transparent); margin: 20px 0;">
        """,
        unsafe_allow_html=True
    )
    
    st.sidebar.markdown(
        """
        <p style="color: #475569; font-size: 0.75rem; text-transform: uppercase; font-weight: 700; letter-spacing: 1px; margin-bottom: 8px;">
            System Control
        </p>
        """, 
        unsafe_allow_html=True
    )
    
    # Model Quick Status displayed in sidebar
    st.sidebar.markdown(
        """
        <div style="background: rgba(15, 23, 42, 0.5); padding: 16px; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05); margin-top: 20px;">
            <div style="display: flex; align-items: center; margin-bottom: 6px;">
                <span class="pulsing-dot"></span>
                <span style="color: #cbd5e1; font-weight: 700; font-size: 0.82rem; font-family: 'Outfit', sans-serif;">🤖 Model Active</span>
            </div>
            <p style="color: #10b981; font-size: 0.78rem; font-weight: 600; margin: 4px 0 0 0;">Random Forest Classifier</p>
            <p style="color: #64748b; font-size: 0.7rem; margin: 3px 0 0 0; line-height: 1.25;">Strict Pre-release Non-leakage Pipeline</p>
        </div>
        <style>
            .pulsing-dot {
                width: 8px;
                height: 8px;
                background-color: #10b981;
                border-radius: 50%;
                display: inline-block;
                box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
                animation: pulse 1.6s infinite cubic-bezier(0.66, 0, 0, 1);
                margin-right: 8px;
            }
            @keyframes pulse {
                0% {
                    box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
                }
                70% {
                    box-shadow: 0 0 0 8px rgba(16, 185, 129, 0);
                }
                100% {
                    box-shadow: 0 0 0 0 rgba(16, 185, 129, 0);
                }
            }
        </style>
        """,
        unsafe_allow_html=True
    )
