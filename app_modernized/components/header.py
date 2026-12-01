import streamlit as st
import datetime

def render_header():
    """
    Render a clean, modern, Dribbble-inspired horizontal top navigation bar
    with inline text link options, a solid highlighted action button, 
    and a subtle User Profile area with login timestamps.
    """
    # Initialize session state for user session
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    if "login_time" not in st.session_state:
        st.session_state.login_time = None
    if "show_login_form" not in st.session_state:
        st.session_state.show_login_form = False
    if "show_signup_form" not in st.session_state:
        st.session_state.show_signup_form = False

    # 1. CSS Stylesheet injecting Dribbble navigation style overrides
    st.markdown(
        """
        <style>
        /* Custom horizontal header layout styles */
        .header-container {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid #1e293b;
            margin-bottom: 25px;
        }
        
        /* Custom navbar styles to remove default Streamlit button backgrounds */
        div[data-testid="stColumn"] button[key^="nav_"] {
            background-color: transparent !important;
            border: none !important;
            color: #9ca3af !important;
            font-size: 0.92rem !important;
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-weight: 500 !important;
            padding: 4px 8px !important;
            box-shadow: none !important;
            transition: color 0.15s ease-in-out !important;
            cursor: pointer;
            text-align: center;
        }
        div[data-testid="stColumn"] button[key^="nav_"]:hover {
            color: #f8fafc !important;
        }
        
        /* Active page styling as a clean pill outline */
        div[data-testid="stColumn"] button[key^="nav_active_"] {
            background-color: rgba(99, 102, 241, 0.1) !important;
            border: 1px solid rgba(99, 102, 241, 0.3) !important;
            color: #818cf8 !important;
            font-weight: 700 !important;
            border-radius: 20px !important;
            padding: 4px 14px !important;
        }
        
        /* Auth Sign Up styled as a solid pill button (matches Dribbble "Share my work") */
        div[data-testid="stColumn"] button[key="btn_signup_dribbble"] {
            background-color: #4f46e5 !important; /* Solid Indigo */
            color: #ffffff !important;
            border: 1px solid #6366f1 !important;
            border-radius: 20px !important;
            font-weight: 600 !important;
            padding: 5px 16px !important;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1) !important;
        }
        div[data-testid="stColumn"] button[key="btn_signup_dribbble"]:hover {
            background-color: #4338ca !important;
            border-color: #4f46e5 !important;
        }
        
        /* Auth Sign In styled as a clean text link */
        div[data-testid="stColumn"] button[key="btn_signin_dribbble"] {
            background-color: transparent !important;
            border: none !important;
            color: #cbd5e1 !important;
            font-weight: 500 !important;
            font-size: 0.92rem !important;
            box-shadow: none !important;
        }
        div[data-testid="stColumn"] button[key="btn_signin_dribbble"]:hover {
            color: #f8fafc !important;
            text-decoration: underline !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # 2. Main Header layout grid (using Streamlit columns)
    # col_logo (logo), col_links (7 pages), col_auth (login/actions)
    cols = st.columns([1.6, 0.8, 0.7, 0.9, 1.0, 0.8, 0.9, 0.6, 2.7])
    col_logo = cols[0]
    col_navs = cols[1:8]
    col_auth = cols[8]

    # Logo
    with col_logo:
        st.markdown(
            """
            <div style="padding-top: 6px;">
                <span style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 1.25rem; color: #ffffff; letter-spacing: -0.5px;">
                    🎬 CINEMETRICS
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Navigation Links (Horizontal inline style)
    nav_items = [
        ("Dashboard", "Dashboard"),
        ("Predict", "Predict"),
        ("Analytics", "Analytics"),
        ("Performance", "Performance"),
        ("Factors", "Features"),
        ("Movie DB", "Movies"),
        ("About", "About")
    ]

    for i, (label, target) in enumerate(nav_items):
        with col_navs[i]:
            is_active = (st.session_state.active_page == target)
            btn_key = f"nav_active_{target.lower()}" if is_active else f"nav_{target.lower()}"
            if st.button(label, key=btn_key, use_container_width=True):
                st.session_state.active_page = target
                st.session_state.show_login_form = False
                st.session_state.show_signup_form = False
                st.rerun()

    # Auth & Profile Area (Right aligned)
    with col_auth:
        if not st.session_state.logged_in:
            c1, c2, c3 = st.columns([1, 2.5, 3])
            with c1:
                # Decorative search icon placeholder
                st.markdown(
                    """
                    <div style="padding-top: 8px; text-align: center; color: #9ca3af; cursor: pointer;">
                        🔍
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            with c2:
                if st.button("Sign In", key="btn_signin_dribbble", use_container_width=True):
                    st.session_state.show_login_form = True
                    st.session_state.show_signup_form = False
                    st.rerun()
            with c3:
                if st.button("Sign Up", key="btn_signup_dribbble", use_container_width=True):
                    st.session_state.show_signup_form = True
                    st.session_state.show_login_form = False
                    st.rerun()
        else:
            # User is logged in: render profile dropdown and last login timestamp
            c_info, c_action = st.columns([4, 2])
            
            with c_info:
                last_login_text = ""
                if st.session_state.login_time:
                    last_login_text = f"<div style='font-size: 0.68rem; color: #6b7280; margin-top: -2px;'>Last login: {st.session_state.login_time}</div>"
                
                st.markdown(
                    f"""
                    <div style="text-align: right; padding-right: 5px; font-family: 'Plus Jakarta Sans', sans-serif;">
                        <span style="font-size: 0.88rem; font-weight: 600; color: #cbd5e1; display: block;">👤 {st.session_state.user_name}</span>
                        {last_login_text}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
            with c_action:
                if st.button("Sign Out", key="btn_signout_dribbble", type="secondary", use_container_width=True):
                    st.session_state.logged_in = False
                    st.session_state.user_name = ""
                    st.session_state.login_time = None
                    st.session_state.show_login_form = False
                    st.session_state.show_signup_form = False
                    st.rerun()

    # Expandable Login Form
    if st.session_state.show_login_form and not st.session_state.logged_in:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container():
            st.markdown(
                """
                <div style="background: #111827; border: 1px solid #1f2937; padding: 20px; border-radius: 6px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <h3 style="margin-top: 0; color: #ffffff; font-size: 1.05rem; font-family: 'Outfit', sans-serif;">👤 Sign In to Your Presenter Account</h3>
                    <p style="font-size: 0.8rem; color: #9ca3af; margin-top: -5px; margin-bottom: 15px;">Input credentials below to authenticate your academic session.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            c1, c2 = st.columns(2)
            with c1:
                username = st.text_input("Username or Email", value="MSc Student")
            with c2:
                password = st.text_input("Password", type="password", value="admin")
                
            cb1, cb2, _ = st.columns([1.2, 1, 6])
            with cb1:
                if st.button("Submit Login", key="btn_submit_login_dribbble", type="primary"):
                    st.session_state.logged_in = True
                    st.session_state.user_name = username
                    st.session_state.login_time = datetime.datetime.now().strftime("%b %d, %H:%M")
                    st.session_state.show_login_form = False
                    st.rerun()
            with cb2:
                if st.button("Cancel", key="btn_cancel_login_dribbble"):
                    st.session_state.show_login_form = False
                    st.rerun()

    # Expandable Sign Up Form
    if st.session_state.show_signup_form and not st.session_state.logged_in:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container():
            st.markdown(
                """
                <div style="background: #111827; border: 1px solid #1f2937; padding: 20px; border-radius: 6px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <h3 style="margin-top: 0; color: #ffffff; font-size: 1.05rem; font-family: 'Outfit', sans-serif;">📝 Create Presenter Session Profile</h3>
                    <p style="font-size: 0.8rem; color: #9ca3af; margin-top: -5px; margin-bottom: 15px;">Establish a session profile for the MSc Board presentation.</p>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            c1, c2 = st.columns(2)
            with c1:
                fullname = st.text_input("Full Name", value="Academic Presenter")
            with c2:
                email = st.text_input("Email Address", value="presenter@university.edu")
                
            cb1, cb2, _ = st.columns([1.4, 1, 6])
            with cb1:
                if st.button("Create Profile", key="btn_submit_signup_dribbble", type="primary"):
                    st.session_state.logged_in = True
                    st.session_state.user_name = fullname
                    st.session_state.login_time = datetime.datetime.now().strftime("%b %d, %H:%M")
                    st.session_state.show_signup_form = False
                    st.rerun()
            with cb2:
                if st.button("Cancel", key="btn_cancel_signup_dribbble"):
                    st.session_state.show_signup_form = False
                    st.rerun()

    # Bottom border separator line
    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)
