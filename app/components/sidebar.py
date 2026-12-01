import streamlit as st


def render_sidebar():
    """Render a professional, minimal sidebar header and status info."""
    st.sidebar.markdown(
        """<div style="text-align: center; padding: 20px 0 10px 0;">
<div style="display: inline-block; background: #374151; padding: 10px; border-radius: 6px; margin-bottom: 12px; border: 1px solid #4b5563;">
<span style="font-size: 1.5rem; line-height: 1;">🎬</span>
</div>
<h2 style="color: #f8fafc; margin: 0; font-family: 'Outfit', sans-serif; font-size: 1.5rem; letter-spacing: -0.5px;">CINEMETRICS</h2>
<p style="color: #9ca3af; font-size: 0.82rem; margin: 4px 0 10px 0; font-family: 'Plus Jakarta Sans', sans-serif;">Movie Success Prediction System</p>
<span style="background-color: rgba(99, 102, 241, 0.08); color: #818cf8; padding: 4px 10px; border-radius: 4px; font-size: 0.7rem; font-weight: 600; border: 1px solid rgba(99, 102, 241, 0.15); letter-spacing: 0.3px;">
MSc Computer Science Project
</span>
</div>
<hr style="border: 0; height: 1px; background: #1f2937; margin: 20px 0;">""",
        unsafe_allow_html=True
    )
    
    st.sidebar.markdown(
        """<p style="color: #4b5563; font-size: 0.72rem; text-transform: uppercase; font-weight: 700; letter-spacing: 1px; margin-bottom: 8px;">
System Control
</p>""", 
        unsafe_allow_html=True
    )
    
    # Model Quick Status displayed in sidebar (Minimalist)
    st.sidebar.markdown(
        """<div style="background: #111827; padding: 16px; border-radius: 6px; border: 1px solid #1f2937; margin-top: 20px;">
<div style="display: flex; align-items: center; margin-bottom: 6px;">
<span style="width: 8px; height: 8px; background-color: #10b981; border-radius: 50%; display: inline-block; margin-right: 8px;"></span>
<span style="color: #cbd5e1; font-weight: 700; font-size: 0.82rem; font-family: 'Outfit', sans-serif;">🤖 Model Active</span>
</div>
<p style="color: #10b981; font-size: 0.78rem; font-weight: 600; margin: 4px 0 0 0;">Random Forest Classifier</p>
<p style="color: #64748b; font-size: 0.7rem; margin: 3px 0 0 0; line-height: 1.25;">Strict Pre-release Non-leakage Pipeline</p>
</div>""",
        unsafe_allow_html=True
    )
