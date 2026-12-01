import streamlit as st
import sys
from pathlib import Path

# Add project root directory to python path
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from app_modern.components.header import render_header
from app_modern.components.sidebar import render_sidebar
from app_modern.views.page_dashboard import render_dashboard_page
from app_modern.views.page_predict import render_predict_page
from app_modern.views.page_analytics import render_analytics_page
from app_modern.views.page_performance import render_performance_page
from app_modern.views.page_feature_importance import render_feature_importance_page
from app_modern.views.page_about import render_about_page
from app_modern.views.page_movies import render_movies_page


def main():
    st.set_page_config(
        page_title="CINEMETRICS - Movie Success Prediction System",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom Minimal Academic Theme CSS (Avoiding excessive gradients, animations, shadows, bright colors, rounded corners)
    st.markdown(
        """
        <style>
        /* Google Fonts Import */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        /* Global style configurations */
        .stApp {
            background-color: #0b0f17; /* Solid deep charcoal */
            color: #f1f5f9;
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Headings styling */
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Outfit', sans-serif !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            color: #f8fafc;
        }

        /* Sidebar container styling (Minimalist) */
        [data-testid="stSidebar"] {
            background-color: #0d121c !important;
            border-right: 1px solid #1e293b !important;
        }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        
        /* Hide sidebar radio page selectors since navigation is at top */
        [data-testid="stSidebar"] div[role="radiogroup"] {
            display: none !important;
        }
        [data-testid="stSidebar"] div[data-testid="stSidebarUserContent"] hr {
            display: none !important;
        }

        /* Hide default streamlit elements */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        .stDeployButton {display:none;}
        [data-testid="stHeader"] {display:none;}

        /* Clean Academic Visual Cards */
        .premium-card {
            background: #111827; /* Solid dark */
            border: 1px solid #1f2937; /* Clean outline */
            border-radius: 6px; /* Conservative rounding */
            padding: 24px;
            box-shadow: none; /* No excessive shadows */
            margin-bottom: 20px;
        }

        /* Input Elements (Flat styling with outline borders) */
        div[data-baseweb="select"] > div {
            background-color: #0b0f17 !important;
            border: 1px solid #374151 !important;
            border-radius: 6px !important;
            color: #f8fafc !important;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        div[data-baseweb="select"] > div:hover {
            border-color: #6366f1 !important;
        }
        input, select, textarea {
            background-color: #0b0f17 !important;
            border: 1px solid #374151 !important;
            border-radius: 6px !important;
            color: #f8fafc !important;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }
        
        /* Checkboxes and widget labels */
        label[data-testid="stWidgetLabel"] p {
            color: #9ca3af !important;
            font-size: 0.85rem !important;
            font-weight: 500 !important;
            font-family: 'Plus Jakarta Sans', sans-serif !important;
        }

        /* Flat Academic Buttons (Clean solid Indigo/Slate, no gradients, no shadows) */
        .stButton>button, .stFormSubmitButton>button {
            background-color: #374151 !important; /* Secondary Gray */
            color: #f3f4f6 !important;
            border: 1px solid #4b5563 !important;
            font-family: 'Outfit', sans-serif !important;
            font-weight: 600 !important;
            border-radius: 6px !important;
            padding: 6px 10px !important;
            font-size: 0.85rem !important;
            box-shadow: none !important;
            transition: background 0.15s ease-in-out !important;
            width: 100%;
            cursor: pointer;
        }
        
        /* Primary buttons (type="primary") styling */
        .stButton>button[kind="primary"], .stFormSubmitButton>button[kind="primary"] {
            background-color: #4f46e5 !important; /* Solid Indigo */
            color: #ffffff !important;
            border: 1px solid #6366f1 !important;
        }
        
        .stButton>button:hover, .stFormSubmitButton>button:hover {
            background-color: #4b5563 !important;
            border-color: #6b7280 !important;
        }
        
        .stButton>button[kind="primary"]:hover, .stFormSubmitButton>button[kind="primary"]:hover {
            background-color: #4338ca !important;
            border-color: #4f46e5 !important;
        }

        /* Custom Tabs styling */
        button[data-baseweb="tab"] {
            font-family: 'Outfit', sans-serif !important;
            font-size: 0.95rem !important;
            color: #9ca3af !important;
            transition: all 0.15s ease !important;
            border-bottom: 2px solid transparent !important;
            background: transparent !important;
        }
        button[data-baseweb="tab"]:hover {
            color: #f9fafb !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            color: #6366f1 !important;
            border-bottom-color: #6366f1 !important;
            font-weight: 700 !important;
        }

        /* Scrollbars customization */
        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0b0f17;
        }
        ::-webkit-scrollbar-thumb {
            background: #1f2937;
            border-radius: 3px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #374151;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # Render Top Navigation Header & Router Controls
    render_header()

    # Render Sidebar Branding / Model details (without page selector)
    render_sidebar()

    # Route page selection from session state
    page = st.session_state.get("active_page", "Dashboard")

    if page == "Dashboard":
        render_dashboard_page()
    elif page == "Predict":
        render_predict_page()
    elif page == "Analytics":
        render_analytics_page()
    elif page == "Performance":
        render_performance_page()
    elif page == "Features":
        render_feature_importance_page()
    elif page == "Movies":
        render_movies_page()
    elif page == "About":
        render_about_page()


if __name__ == "__main__":
    main()
