import streamlit as st
import datetime
from model_improvement.src.prediction import ImprovedMoviePredictor
from src.config import MAJOR_STUDIOS
from app_modernized.components.pdf_generator import (
    generate_prediction_pdf,
    generate_prediction_json,
    generate_prediction_csv
)


def render_predict_page():
    # Load Predictor
    try:
        predictor = ImprovedMoviePredictor()
    except Exception as e:
        st.error(f"❌ Model Initialization Error: {e}")
        st.warning("Please execute `python -m model_improvement.src.train_model` to generate the model artifacts first.")
        return

    # Hero Title Section & Quick PDF generation button in header
    col_title, col_pdf = st.columns([3, 1])
    with col_title:
        st.markdown(
            """
            <div style="margin-bottom: 25px;">
                <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                    🔮 Predict Movie Success
                </h1>
                <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                    Input pre-release movie parameters below to estimate commercial viability (ROI &ge; 2.0x).
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col_pdf:
        # Check if prediction results exist in session state to enable PDF generation
        if "prediction_result" in st.session_state and st.session_state.prediction_result is not None:
            try:
                user_inp = st.session_state.get("prediction_user_input", {})
                pdf_data = generate_prediction_pdf(
                    user_inp, 
                    st.session_state.prediction_result
                )
                title_slug = user_inp.get("movie_title", "film_project").replace(" ", "_").lower()
                st.markdown("<div style='padding-top: 15px;'>", unsafe_allow_html=True)
                st.download_button(
                    label="📄 Export PDF Report",
                    data=pdf_data,
                    file_name=f"cinemetrics_forecast_{title_slug}_{datetime.date.today()}.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    key="predict_pdf_download_btn"
                )
                st.markdown("</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"PDF Error: {e}")
        else:
            st.markdown("<div style='padding-top: 15px;'>", unsafe_allow_html=True)
            st.button(
                label="📄 Export PDF Report", 
                disabled=True, 
                help="Please run a prediction first to generate the report.",
                use_container_width=True,
                key="predict_pdf_disabled_btn"
            )
            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    genres = [
        "Action", "Adventure", "Animation", "Comedy", "Crime", 
        "Documentary", "Drama", "Family", "Fantasy", "Foreign", 
        "History", "Horror", "Music", "Mystery", "Romance", 
        "Science Fiction", "TV Movie", "Thriller", "War", "Western"
    ]

    # Form Container
    with st.form(key="movie_prediction_form"):
        
        # Section 1: Movie Identity & Overview Box (2 Features)
        st.markdown(
            """
            <div style="background: rgba(30, 41, 59, 0.4); border: 1px solid #1f2937; border-left: 4px solid #6366f1; border-radius: 8px; padding: 18px 20px; margin-bottom: 22px;">
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                    <span style="font-size: 1.15rem;">🎬</span>
                    <h3 style="color: #f8fafc; font-size: 1.08rem; margin: 0; font-family: 'Outfit', sans-serif;">
                        Movie Identity & Storyline Details
                    </h3>
                </div>
                <p style="color: #9ca3af; font-size: 0.84rem; margin: 0 0 14px 0; font-family: 'Plus Jakarta Sans', sans-serif;">
                    Specify the project name and narrative details below. These values are reflected across all models, dashboards, and export reports.
                </p>
            </div>
            """, 
            unsafe_allow_html=True
        )

        col_name, col_genre = st.columns([1, 1])
        with col_name:
            movie_title = st.text_input(
                "Movie Name / Project Title",
                value=st.session_state.get("prediction_movie_title", "Project Horizon"),
                placeholder="e.g. Inception 2, Leo, Avatar: Fire and Ash...",
                help="Enter or update the title of the movie."
            )
        with col_genre:
            primary_genre = st.selectbox(
                "Primary Genre", 
                options=genres, 
                index=6, # Default to Drama
                help="Select the primary thematic genre of the movie."
            )

        movie_details = st.text_area(
            "Movie Details / Storyline & Synopsis",
            value=st.session_state.get(
                "prediction_movie_details", 
                "An ambitious cinematic production focusing on high-stakes narrative tension, compelling character arcs, and cutting-edge visual storytelling."
            ),
            placeholder="Enter or update the movie plot overview, logline, thematic premise, or production details...",
            height=90,
            help="Enter or update detailed story premises, synopsis, or project background."
        )

        col_info_1, col_info_2 = st.columns(2)
        with col_info_1:
            runtime = st.slider(
                "Expected Runtime (Minutes)",
                min_value=60,
                max_value=240,
                value=105,
                step=5,
                help="The planned running duration of the film in minutes."
            )

        with col_info_2:
            is_english = st.radio(
                "Original Language",
                options=["English", "Non-English"],
                index=0,
                horizontal=True,
                help="Select the primary original language of the production."
            )

        num_keywords = st.slider(
            "Estimated Descriptive Keywords",
            min_value=1,
            max_value=30,
            value=12,
            help="Estimated number of core narrative tags/keywords (e.g. 'superhero', 'sequel', 'space')."
        )

        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.05); margin: 15px 0;'>", unsafe_allow_html=True)
        
        # Section 2: Financial Information
        st.markdown(
            """
            <h3 style='color: #cbd5e1; font-size: 1.1rem; border-left: 3px solid #eab308; padding-left: 10px; margin-top: 0; margin-bottom: 20px; font-family: "Outfit", sans-serif;'>
                💰 Financial Information
            </h3>
            """, 
            unsafe_allow_html=True
        )
        col_fin1, col_fin2 = st.columns(2)
        with col_fin1:
            budget = st.number_input(
                "Production Budget ($ USD)",
                min_value=100_000,
                max_value=500_000_000,
                value=35_000_000,
                step=1_000_000,
                help="Estimated production budget in USD (excluding marketing costs)."
            )
        with col_fin2:
            release_date = st.date_input(
                "Planned Release Date",
                value=datetime.date(2026, 6, 12),
                help="The planned theatrical release date. Season and temporal trends are extracted from this."
            )

        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.05); margin: 15px 0;'>", unsafe_allow_html=True)

        # Section 3: Creative & Production Context
        st.markdown(
            """
            <h3 style='color: #cbd5e1; font-size: 1.1rem; border-left: 3px solid #06b6d4; padding-left: 10px; margin-top: 0; margin-bottom: 20px; font-family: "Outfit", sans-serif;'>
                🎭 Creative & Production Context
            </h3>
            """, 
            unsafe_allow_html=True
        )
        
        col_context_1, col_context_2 = st.columns(2)

        with col_context_1:
            major_studio = st.checkbox(
                "Backed by Major Studio?",
                value=True,
                help="Check if backed by a major studio (e.g. Warner Bros, Disney, Universal)."
            )

            is_us_prod = st.checkbox(
                "US Production Country?", 
                value=True,
                help="Check if the primary production country includes the United States."
            )

            num_production_companies = st.slider(
                "Number of Production Companies Involved",
                min_value=1,
                max_value=10,
                value=3,
                help="The number of production studios or financing companies co-credited."
            )

        with col_context_2:
            # 1. Director & Writer (UI only)
            writers = [
                "None (Not listed / Default)",
                "Mani Ratnam", "Vetrimaaran", "Karthik Subbaraj", "Lokesh Kanagaraj",
                "Gautham Vasudev Menon", "Thiagarajan Kumararaja", "Pa. Ranjith", "Mysskin",
                "Selvaraghavan", "Bala", "A. R. Murugadoss", "H. Vinoth",
                "Mari Selvaraj", "Nalan Kumarasamy", "C. Prem Kumar", "Madonne Ashwin",
                "Arun Matheswaran", "Nelson Dilipkumar", "Ram", "Raju Murugan"
            ]
            director_writer = st.selectbox(
                "Director & Writer",
                options=writers,
                help="Specify the movie's director and writer. (Note: These crew features are not present in the TMDb dataset or prediction model)."
            )

            # 2. Lead Cast (Stars) (UI only)
            stars = [
                # Male Lead Actors
                "Rajinikanth", "Kamal Haasan", "Vijay", "Ajith Kumar", "Suriya",
                "Dhanush", "Vikram", "Karthi", "Silambarasan TR", "Vijay Sethupathi",
                "Sivakarthikeyan", "Jayam Ravi", "Arya", "Vishal", "Madhavan",
                "Siddharth", "Fahadh Faasil", "Dulquer Salmaan", "Prabhas", "Shah Rukh Khan",
                # Female Lead Actors
                "Nayanthara", "Trisha Krishnan", "Samantha Ruth Prabhu", "Anushka Shetty", "Jyothika",
                "Keerthy Suresh", "Sai Pallavi", "Aishwarya Rajesh", "Priya Bhavani Shankar", "Andrea Jeremiah",
                "Tamannaah Bhatia", "Shruti Haasan", "Amala Paul", "Raashii Khanna", "Anjali",
                "Nazriya Nazim", "Kalyani Priyadarshan", "Pooja Hegde", "Rashmika Mandanna", "Deepika Padukone"
            ]
            lead_cast = st.multiselect(
                "Lead Cast (Stars)",
                options=stars,
                help="Specify the movie's lead actors. (Note: Actor/cast features are not present in the TMDb dataset or prediction model)."
            )

            # 3. Music Director (UI only)
            music_directors = [
                "None (Not listed / Default)",
                "A. R. Rahman", "Ilaiyaraaja", "Anirudh Ravichander", "Yuvan Shankar Raja",
                "Harris Jayaraj", "G. V. Prakash Kumar", "Santhosh Narayanan", "D. Imman",
                "A. R. Raihana", "Vidyasagar", "Deva", "Mani Sharma",
                "Thaman S", "Sam C. S", "Sean Roldan", "Govind Vasantha",
                "Ghibran", "Justin Prabhakaran", "Vivek-Mervin", "Pradeep Kumar"
            ]
            music_director = st.selectbox(
                "Music Director",
                options=music_directors,
                help="Specify the movie's composer or music director. (Note: Music director features are not present in the TMDb dataset or prediction model)."
            )

        st.markdown("<br>", unsafe_allow_html=True)
        submit_btn = st.form_submit_button("🚀 Predict Movie Success", type="primary")

    # Process Prediction
    if submit_btn:
        user_input = {
            "movie_title": movie_title.strip() if movie_title.strip() else "Untitled Film Project",
            "movie_details": movie_details.strip() if movie_details.strip() else "",
            "budget": budget,
            "primary_genre": primary_genre,
            "release_date": str(release_date),
            "runtime": runtime,
            "major_studio": major_studio,
            "num_production_companies": num_production_companies,
            "num_keywords": num_keywords,
            "original_language": "en" if is_english == "English" else "fr",
            "is_english": (is_english == "English"),
            "is_us_production": is_us_prod,
            "director_writer": director_writer,
            "lead_cast": ", ".join(lead_cast) if lead_cast else "None",
            "music_director": music_director,
        }

        with st.spinner("Analyzing historical patterns and computing Random Forest probabilities..."):
            result = predictor.predict_single_movie(user_input)

        st.session_state.prediction_result = result
        st.session_state.prediction_user_input = user_input
        st.session_state.prediction_movie_title = user_input["movie_title"]
        st.session_state.prediction_movie_details = user_input["movie_details"]
        st.session_state.prediction_budget = budget
        st.session_state.prediction_primary_genre = primary_genre
        st.session_state.prediction_director_writer = director_writer
        st.session_state.prediction_lead_cast = user_input["lead_cast"]
        st.session_state.prediction_music_director = music_director
        st.session_state.prediction_runtime = runtime
        st.session_state.prediction_major_studio = major_studio
        st.session_state.prediction_is_us_prod = is_us_prod
        st.session_state.prediction_is_english = is_english
        st.rerun()

    # Render results if present in session state
    if "prediction_result" in st.session_state and st.session_state.prediction_result is not None:
        result = st.session_state.prediction_result
        user_input = st.session_state.prediction_user_input
        budget = st.session_state.prediction_budget
        primary_genre = st.session_state.prediction_primary_genre
        director_writer = st.session_state.prediction_director_writer
        lead_cast = st.session_state.prediction_lead_cast
        music_director = st.session_state.prediction_music_director
        runtime = st.session_state.prediction_runtime
        major_studio = st.session_state.prediction_major_studio
        is_us_prod = st.session_state.prediction_is_us_prod
        is_english = st.session_state.prediction_is_english
        cur_title = user_input.get("movie_title", "Project Horizon")
        cur_details = user_input.get("movie_details", "")

        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 20px 0;'>", unsafe_allow_html=True)
        st.markdown(
            f"""
            <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 20px;">
                <h2 style="color: #cbd5e1; font-size: 1.5rem; margin: 0; font-family: 'Outfit', sans-serif;">
                    🎯 Prediction Results: <span style="color: #818cf8;">{cur_title}</span>
                </h2>
            </div>
            """, 
            unsafe_allow_html=True
        )

        res_col1, res_col2 = st.columns([3, 2])

        with res_col1:
            prob_succ = result["success_probability"]
            prob_unsucc = result["unsuccessful_probability"]
            
            # Clean flat visual card
            if result["is_successful"]:
                status_color = "#10b981"  # Emerald
                bg_color = "rgba(16, 185, 129, 0.08)"
                res_label = "Greenlight: Commercially Viable"
                res_icon = "🎉"
            else:
                status_color = "#ef4444"  # Red
                bg_color = "rgba(239, 68, 68, 0.08)"
                res_label = "Caution: Commercial Risk"
                res_icon = "⚠️"

            # Flat Cinematic Ticket layout
            st.markdown(
                f"""
                <div style="
                    background: {bg_color};
                    border: 1px solid #1f2937;
                    border-left: 5px solid {status_color};
                    padding: 24px;
                    border-radius: 6px;
                    font-family: 'Plus Jakarta Sans', sans-serif;
                    margin-bottom: 20px;
                ">
                    <div style="display: flex; flex-direction: column; gap: 8px;">
                        <span style="font-size: 0.72rem; text-transform: uppercase; font-weight: 700; color: #9ca3af; letter-spacing: 1px;">Prediction Verdict</span>
                        <div style="display: flex; align-items: center; gap: 10px;">
                            <span style="font-size: 1.6rem; line-height: 1;">{res_icon}</span>
                            <span style="color: #ffffff; font-size: 1.35rem; font-weight: 800; font-family: 'Outfit', sans-serif;">{res_label}</span>
                        </div>
                        <p style="margin: 6px 0 0 0; color: #9ca3af; font-size: 0.9rem; line-height: 1.5;">
                            The pre-release forecasting pipeline estimates a <strong>{prob_succ}%</strong> probability of commercial viability (ROI &ge; 2.0x, target gross: <strong>${budget * 2:,.0f}</strong>) based on the supplied attributes.
                        </p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Flat progress bar indicator with solid Indigo track
            st.markdown(
                f"""
                <div style="margin-bottom: 20px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span style="color: #cbd5e1; font-size: 0.82rem; font-weight: 600;">Success Probability Meter</span>
                        <span style="color: {status_color}; font-weight: 800; font-size: 1rem;">{prob_succ}%</span>
                    </div>
                    <div style="background: #1f2937; height: 10px; border-radius: 3px; overflow: hidden; width: 100%; border: 1px solid #374151;">
                        <div style="background: #6366f1; height: 100%; width: {prob_succ}%; border-radius: 3px;"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Probability Breakdown Table (Flat)
            st.markdown(
                f"""
                <div style="background-color: #111827; padding: 16px 18px; border-radius: 6px; border: 1px solid #1f2937; font-family: 'Plus Jakarta Sans', sans-serif; margin-bottom: 20px;">
                    <table style="width: 100%; border-collapse: collapse; color: #cbd5e1; font-size: 0.88rem;">
                        <tr style="border-bottom: 1px solid #1f2937;">
                            <td style="padding: 8px 0; font-weight: 500; color: #9ca3af;">Success Probability Class (1):</td>
                            <td style="padding: 8px 0; text-align: right; color: #10b981; font-weight: bold;">{prob_succ}%</td>
                        </tr>
                        <tr style="border-bottom: 1px solid #1f2937;">
                            <td style="padding: 8px 0; font-weight: 500; color: #9ca3af;">Unsuccessful Probability Class (0):</td>
                            <td style="padding: 8px 0; text-align: right; color: #ef4444; font-weight: bold;">{prob_unsucc}%</td>
                        </tr>
                        <tr>
                            <td style="padding: 8px 0; font-weight: 500; color: #9ca3af;">Model Confidence Score:</td>
                            <td style="padding: 8px 0; text-align: right; color: #38bdf8; font-weight: bold;">
                                {result['confidence_level']}
                            </td>
                        </tr>
                    </table>
                </div>
                """,
                unsafe_allow_html=True
            )

        with res_col2:
            st.markdown(
                """
                <h4 style='margin-top: 0; color: #cbd5e1; font-size: 0.95rem; font-family: "Outfit", sans-serif; margin-bottom: 12px;'>
                    📋 Supplied Feature Summary
                </h4>
                """, 
                unsafe_allow_html=True
            )
            
            features_list = [
                ("Project Title", cur_title, "#6366f1"),
                ("Production Budget", f"${budget:,.0f}", "#3b82f6"),
                ("Target 2.0x Gross", f"${budget * 2:,.0f}", "#10b981"),
                ("Budget Category", result["feature_summary"]["budget_tier"], "#818cf8"),
                ("Primary Genre", primary_genre, "#ec4899"),
                ("Director & Writer", director_writer.split(" (")[0], "#a7f3d0"),
                ("Lead Cast", lead_cast.split(" (")[0], "#f472b6"),
                ("Music Director", music_director.split(" (")[0], "#fbbf24"),
                ("Planned Season", result["feature_summary"]["release_season"], "#06b6d4"),
                ("Runtime Duration", f"{runtime} minutes", "#f59e0b"),
                ("Major Studio Backed", "Yes" if major_studio else "No", "#10b981"),
                ("US Production", "Yes" if is_us_prod else "No", "#818cf8"),
                ("Spoken Language", "English" if is_english == "English" else "Other", "#cbd5e1"),
            ]
            
            rows_html = ""
            for name, val, dot_color in features_list:
                rows_html += f"""
                <div style="display: flex; justify-content: space-between; align-items: center; padding: 7px 12px; background: rgba(255,255,255,0.01); border-radius: 4px; border: 1px solid #1f2937; margin-bottom: 5px;">
                    <div style="display: flex; align-items: center; gap: 8px;">
                        <span style="width: 6px; height: 6px; background-color: {dot_color}; border-radius: 50%;"></span>
                        <span style="color: #9ca3af; font-size: 0.78rem; font-weight: 500;">{name}</span>
                    </div>
                    <span style="color: #f3f4f6; font-size: 0.8rem; font-weight: 700;">{val}</span>
                </div>
                """
                
            st.markdown(
                f"""
                <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 12px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    {rows_html}
                </div>
                """,
                unsafe_allow_html=True
            )

        # Movie Storyline & Details Box in Results if provided
        if cur_details:
            st.markdown(
                f"""
                <div style="background: #111827; border: 1px solid #1f2937; border-left: 3px solid #818cf8; border-radius: 6px; padding: 14px 18px; margin-top: 15px; font-family: 'Plus Jakarta Sans', sans-serif;">
                    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 6px;">
                        <span style="font-size: 0.95rem;">📖</span>
                        <span style="color: #cbd5e1; font-weight: 700; font-size: 0.82rem; text-transform: uppercase; letter-spacing: 0.5px;">Movie Overview & Storyline Details</span>
                    </div>
                    <p style="color: #9ca3af; font-size: 0.85rem; line-height: 1.5; margin: 0; font-style: italic;">
                        "{cur_details}"
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Professional Export Section
        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0 20px 0;'>", unsafe_allow_html=True)
        
        st.markdown(
            """
            <div style="margin-bottom: 18px;">
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                    <span style="font-size: 1.25rem;">📥</span>
                    <h3 style="color: #f8fafc; font-size: 1.2rem; margin: 0; font-family: 'Outfit', sans-serif;">
                        Export Prediction & Analysis Dossier
                    </h3>
                </div>
                <p style="color: #9ca3af; font-size: 0.88rem; margin: 0; font-family: 'Plus Jakarta Sans', sans-serif;">
                    Download and share this forecast in professional formats for executive reporting, financial spreadsheets, or automated pipelines.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        title_slug = cur_title.replace(" ", "_").lower()
        today_slug = datetime.date.today().strftime("%Y%m%d")

        try:
            pdf_bytes = generate_prediction_pdf(user_input, result)
            json_str = generate_prediction_json(user_input, result)
            csv_str = generate_prediction_csv(user_input, result)
        except Exception as e:
            st.error(f"Error preparing export data: {e}")
            pdf_bytes, json_str, csv_str = None, None, None

        col_exp1, col_exp2, col_exp3 = st.columns(3)

        with col_exp1:
            st.markdown(
                """
                <div style="background: #111827; border: 1px solid #1f2937; border-radius: 8px; padding: 18px 16px; margin-bottom: 10px; border-top: 3px solid #6366f1;">
                    <div style="font-weight: 700; color: #f8fafc; font-size: 0.95rem; margin-bottom: 4px; font-family: 'Outfit', sans-serif;">📄 Executive PDF Dossier</div>
                    <div style="color: #9ca3af; font-size: 0.78rem; line-height: 1.4; margin-bottom: 14px;">Academic & boardroom-ready PDF with verdict badge, feature audit & methodology.</div>
                """,
                unsafe_allow_html=True
            )
            if pdf_bytes:
                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_bytes,
                    file_name=f"cinemetrics_forecast_{title_slug}_{today_slug}.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    key="res_pdf_dl_btn"
                )
            st.markdown("</div>", unsafe_allow_html=True)

        with col_exp2:
            st.markdown(
                """
                <div style="background: #111827; border: 1px solid #1f2937; border-radius: 8px; padding: 18px 16px; margin-bottom: 10px; border-top: 3px solid #10b981;">
                    <div style="font-weight: 700; color: #f8fafc; font-size: 0.95rem; margin-bottom: 4px; font-family: 'Outfit', sans-serif;">📊 Audit JSON Package</div>
                    <div style="color: #9ca3af; font-size: 0.78rem; line-height: 1.4; margin-bottom: 14px;">Structured machine-readable JSON data with metadata, probabilities, and model logs.</div>
                """,
                unsafe_allow_html=True
            )
            if json_str:
                st.download_button(
                    label="📊 Download JSON Package",
                    data=json_str,
                    file_name=f"cinemetrics_analysis_{title_slug}_{today_slug}.json",
                    mime="application/json",
                    use_container_width=True,
                    key="res_json_dl_btn"
                )
            st.markdown("</div>", unsafe_allow_html=True)

        with col_exp3:
            st.markdown(
                """
                <div style="background: #111827; border: 1px solid #1f2937; border-radius: 8px; padding: 18px 16px; margin-bottom: 10px; border-top: 3px solid #f59e0b;">
                    <div style="font-weight: 700; color: #f8fafc; font-size: 0.95rem; margin-bottom: 4px; font-family: 'Outfit', sans-serif;">📑 Tabular Summary (CSV)</div>
                    <div style="color: #9ca3af; font-size: 0.78rem; line-height: 1.4; margin-bottom: 14px;">Tabular matrix for Excel, Google Sheets, box office analysts, and financial modeling.</div>
                """,
                unsafe_allow_html=True
            )
            if csv_str:
                st.download_button(
                    label="📑 Download CSV Sheet",
                    data=csv_str,
                    file_name=f"cinemetrics_summary_{title_slug}_{today_slug}.csv",
                    mime="text/csv",
                    use_container_width=True,
                    key="res_csv_dl_btn"
                )
            st.markdown("</div>", unsafe_allow_html=True)

        # Quick Copy Executive Summary Memo Expander
        with st.expander("📋 View Quick-Copy Executive Summary Memo", expanded=False):
            memo_text = f"""### CINEMETRICS PREDICTIVE FORECAST SUMMARY
**Movie Name**: {cur_title}
**Storyline Details**: {cur_details if cur_details else 'N/A'}
**Date**: {datetime.date.today().strftime('%B %d, %Y')}
**Forecast Verdict**: {'Greenlight: Commercially Viable (ROI >= 2.0x)' if result['is_successful'] else 'Caution: Commercial Risk Detected (ROI < 2.0x)'}
**Commercial Success Probability**: {result['success_probability']}%
**Unsuccessful Probability**: {result['unsuccessful_probability']}%
**Model Confidence**: {result['confidence_level']}

**Key Parameters**:
- Production Budget: ${budget:,.0f} (Tier: {result['feature_summary']['budget_tier']})
- Target 2.0x Revenue Threshold: ${budget * 2:,.0f}
- Primary Genre: {primary_genre}
- Expected Runtime: {runtime} mins
- Planned Season: {result['feature_summary']['release_season']}
- Major Studio Backed: {'Yes' if major_studio else 'No'}
- US Production: {'Yes' if is_us_prod else 'No'}

*Note: Model powered by Tuned Random Forest Classifier trained on pre-release historical patterns.*"""
            st.code(memo_text, language="markdown")

        st.markdown("<br><hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 15px 0;'>", unsafe_allow_html=True)
        # Academic disclaimer styled in banner
        st.markdown(
            f"""
            <div style="background-color: rgba(245, 158, 11, 0.04); border: 1px solid rgba(245, 158, 11, 0.15); border-radius: 6px; padding: 12px 16px; font-family: 'Plus Jakarta Sans', sans-serif;">
                <p style="margin: 0; font-size: 0.8rem; color: #fbbf24; line-height: 1.4;">
                    ⚠️ <strong>Academic Disclaimer</strong>: {result['disclaimer']}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
