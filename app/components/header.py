import streamlit as st


def render_header():
    """
    Render a clean, modern, and minimal top navigation bar with horizontal routing,
    branding, and an interactive login/sign-up session state UI.
    """
    # Initialize session state for user session
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""
    if "show_login_form" not in st.session_state:
        st.session_state.show_login_form = False
    if "show_signup_form" not in st.session_state:
        st.session_state.show_signup_form = False

    # Top Header container using columns
    # col_brand for Title, col_navs for horizontal nav buttons, col_auth for Login/Profile dropdown
    col_brand, col_nav1, col_nav2, col_nav3, col_nav4, col_nav5, col_nav_db, col_nav6, col_auth = st.columns(
        [1.2, 1.0, 0.9, 1.0, 1.1, 1.0, 1.0, 0.8, 1.8]
    )

    with col_brand:
        st.markdown(
            """
            <div style="padding-top: 6px;">
                <span style="font-family: 'Outfit', sans-serif; font-weight: 800; font-size: 1.15rem; color: #ffffff; letter-spacing: -0.5px;">
                    🎬 CINEMETRICS
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Render Horizontal Nav buttons with visual indicators for the active page
    with col_nav1:
        if st.button(
            "Dashboard", 
            type="primary" if st.session_state.active_page == "Dashboard" else "secondary",
            key="top_nav_dash",
            use_container_width=True
        ):
            st.session_state.active_page = "Dashboard"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav2:
        if st.button(
            "Predict", 
            type="primary" if st.session_state.active_page == "Predict" else "secondary",
            key="top_nav_predict",
            use_container_width=True
        ):
            st.session_state.active_page = "Predict"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav3:
        if st.button(
            "Analytics", 
            type="primary" if st.session_state.active_page == "Analytics" else "secondary",
            key="top_nav_analytics",
            use_container_width=True
        ):
            st.session_state.active_page = "Analytics"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav4:
        if st.button(
            "Performance", 
            type="primary" if st.session_state.active_page == "Performance" else "secondary",
            key="top_nav_perf",
            use_container_width=True
        ):
            st.session_state.active_page = "Performance"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav5:
        if st.button(
            "Factors", 
            type="primary" if st.session_state.active_page == "Features" else "secondary",
            key="top_nav_features",
            use_container_width=True
        ):
            st.session_state.active_page = "Features"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav_db:
        if st.button(
            "Movie DB", 
            type="primary" if st.session_state.active_page == "Movies" else "secondary",
            key="top_nav_movies",
            use_container_width=True
        ):
            st.session_state.active_page = "Movies"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    with col_nav6:
        if st.button(
            "About", 
            type="primary" if st.session_state.active_page == "About" else "secondary",
            key="top_nav_about",
            use_container_width=True
        ):
            st.session_state.active_page = "About"
            st.session_state.show_login_form = False
            st.session_state.show_signup_form = False
            st.rerun()

    # User Profile / Login / Sign-up presentation
    with col_auth:
        if not st.session_state.logged_in:
            c_login, c_signup = st.columns(2)
            with c_login:
                if st.button("Login", key="top_auth_login", type="secondary", use_container_width=True):
                    st.session_state.show_login_form = True
                    st.session_state.show_signup_form = False
                    st.rerun()
            with c_signup:
                if st.button("Sign Up", key="top_auth_signup", type="primary", use_container_width=True):
                    st.session_state.show_signup_form = True
                    st.session_state.show_login_form = False
                    st.rerun()
        else:
            # Render a dropdown selectbox for user profile actions
            auth_action = st.selectbox(
                "Profile",
                options=[f"👤 {st.session_state.user_name}", "Sign Out"],
                label_visibility="collapsed",
                key="top_auth_dropdown"
            )
            if auth_action == "Sign Out":
                st.session_state.logged_in = False
                st.session_state.user_name = ""
                st.session_state.show_login_form = False
                st.session_state.show_signup_form = False
                st.rerun()

    # Expandable Login Form
    if st.session_state.show_login_form and not st.session_state.logged_in:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container():
            st.markdown(
                """
                <div style="background: rgba(15, 23, 42, 0.5); border: 1px solid rgba(255, 255, 255, 0.05); padding: 18px; border-radius: 8px;">
                    <span style="font-family: 'Outfit', sans-serif; font-weight: 700; color: #ffffff; font-size: 0.95rem;">👤 Sign In to Session</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            c1, c2 = st.columns(2)
            with c1:
                username = st.text_input("Username / Email", value="MSc Student")
            with c2:
                password = st.text_input("Password", type="password", value="admin")
                
            cb1, cb2, _ = st.columns([1, 1, 4])
            with cb1:
                if st.button("Submit Login", key="btn_submit_login", type="primary"):
                    st.session_state.logged_in = True
                    st.session_state.user_name = username
                    st.session_state.show_login_form = False
                    st.rerun()
            with cb2:
                if st.button("Cancel", key="btn_cancel_login"):
                    st.session_state.show_login_form = False
                    st.rerun()

    # Expandable Sign Up Form
    if st.session_state.show_signup_form and not st.session_state.logged_in:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.container():
            st.markdown(
                """
                <div style="background: rgba(15, 23, 42, 0.5); border: 1px solid rgba(255, 255, 255, 0.05); padding: 18px; border-radius: 8px;">
                    <span style="font-family: 'Outfit', sans-serif; font-weight: 700; color: #ffffff; font-size: 0.95rem;">📝 Create Presenter Session Profile</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            c1, c2 = st.columns(2)
            with c1:
                fullname = st.text_input("Full Name", value="Academic Presenter")
            with c2:
                email = st.text_input("Email Address", value="presenter@university.edu")
                
            cb1, cb2, _ = st.columns([1.2, 1, 4])
            with cb1:
                if st.button("Create Profile", key="btn_submit_signup", type="primary"):
                    st.session_state.logged_in = True
                    st.session_state.user_name = fullname
                    st.session_state.show_signup_form = False
                    st.rerun()
            with cb2:
                if st.button("Cancel", key="btn_cancel_signup"):
                    st.session_state.show_signup_form = False
                    st.rerun()

    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0 25px 0;'>", unsafe_allow_html=True)
