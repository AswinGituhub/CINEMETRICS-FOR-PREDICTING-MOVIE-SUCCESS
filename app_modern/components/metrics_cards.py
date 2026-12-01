import streamlit as st


def render_metric_card(title: str, value: str, subtext: str = "", border_color: str = "#6366f1", icon: str = ""):
    """
    Render a clean, flat, and minimal premium metric card.
    Avoids excessive gradients, shadows, animations, or rounded corners.
    """
    html_code = f"""
    <div style="
        background: #111827;
        padding: 20px 18px;
        border-radius: 6px;
        border: 1px solid #1f2937;
        border-top: 3px solid {border_color};
        margin-bottom: 15px;
        text-align: center;
    ">
        <div style="display: flex; justify-content: center; align-items: center; gap: 8px; margin-bottom: 4px;">
            {f'<span style="font-size: 1rem; filter: opacity(0.8);">{icon}</span>' if icon else ''}
            <p style="color: #9ca3af; font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; margin: 0; font-family: \'Plus Jakarta Sans\', sans-serif;">
                {title}
            </p>
        </div>
        <p style="color: #f9fafb; font-size: 2rem; font-weight: 800; margin: 4px 0; font-family: 'Outfit', 'Inter', sans-serif; letter-spacing: -0.5px;">
            {value}
        </p>
        {f'<p style="color: #4b5563; font-size: 0.78rem; margin: 4px 0 0 0; font-weight: 500; font-family: \'Plus Jakarta Sans\', sans-serif;">{subtext}</p>' if subtext else ''}
    </div>
    """
    st.markdown(html_code, unsafe_allow_html=True)
