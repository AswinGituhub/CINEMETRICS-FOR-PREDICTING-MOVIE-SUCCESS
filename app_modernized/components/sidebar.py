import streamlit as st

def render_sidebar():
    """Render a simplified sidebar detailing model status and info."""
    st.sidebar.markdown(
        """
        <div style="text-align: center; padding: 15px 0 5px 0;">
            <div style="display: inline-block; background: #1e1b4b; padding: 10px; border-radius: 10px; margin-bottom: 8px; border: 1px solid #312e81;">
                <span style="font-size: 1.8rem; line-height: 1;">🎬</span>
            </div>
            <h2 style="color: #f8fafc; margin: 0; font-family: 'Outfit', sans-serif; font-size: 1.4rem; letter-spacing: -0.5px;">CINEMETRICS</h2>
            <p style="color: #64748b; font-size: 0.8rem; margin: 2px 0 8px 0; font-family: 'Plus Jakarta Sans', sans-serif;">Movie Success Prediction System</p>
            <span style="background-color: rgba(99, 102, 241, 0.1); color: #818cf8; padding: 3px 10px; border-radius: 15px; font-size: 0.68rem; font-weight: 600; border: 1px solid rgba(99, 102, 241, 0.2); letter-spacing: 0.3px;">
                MSc Computer Science Project
            </span>
        </div>
        <hr style="border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0;">
        """,
        unsafe_allow_html=True
    )
    
    st.sidebar.markdown(
        """
        <p style="color: #475569; font-size: 0.72rem; text-transform: uppercase; font-weight: 700; letter-spacing: 1px; margin-bottom: 6px;">
            System Details
        </p>
        """, 
        unsafe_allow_html=True
    )
    
    # Model Quick Status displayed in sidebar
    st.sidebar.markdown(
        """
        <div style="background: rgba(15, 23, 42, 0.5); padding: 14px; border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.05); margin-top: 10px;">
            <div style="display: flex; align-items: center; margin-bottom: 4px;">
                <span class="pulsing-dot"></span>
                <span style="color: #cbd5e1; font-weight: 700; font-size: 0.8rem; font-family: 'Outfit', sans-serif;">🤖 Model Active</span>
            </div>
            <p style="color: #10b981; font-size: 0.76rem; font-weight: 600; margin: 4px 0 0 0;">Random Forest Classifier</p>
            <p style="color: #64748b; font-size: 0.68rem; margin: 2px 0 0 0; line-height: 1.25;">Strict Pre-release Non-leakage Pipeline</p>
        </div>
        <style>
            .pulsing-dot {
                width: 7px;
                height: 7px;
                background-color: #10b981;
                border-radius: 50%;
                display: inline-block;
                box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
                animation: pulse 1.6s infinite cubic-bezier(0.66, 0, 0, 1);
                margin-right: 6px;
            }
            @keyframes pulse {
                0% {
                    box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7);
                }
                70% {
                    box-shadow: 0 0 0 6px rgba(16, 185, 129, 0);
                }
                100% {
                    box-shadow: 0 0 0 0 rgba(16, 185, 129, 0);
                }
            }
        </style>
        """,
        unsafe_allow_html=True
    )
