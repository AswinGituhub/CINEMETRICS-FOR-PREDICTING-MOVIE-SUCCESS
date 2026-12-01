import streamlit as st
import pandas as pd
from pathlib import Path
import textwrap

# OLD MOVIE DATASET REMOVED:
# The previous movie dataset has been replaced with the new 130-movie
# English and Non-English movie database.

def render_movies_page():
    # Hero Title Section
    st.markdown(
        """
        <div style="margin-bottom: 25px;">
            <h1 style="color: #f8fafc; font-size: 2.2rem; margin-bottom: 6px; font-family: 'Outfit', sans-serif;">
                🎬 Movie Explorer Database
            </h1>
            <p style='color: #9ca3af; font-size: 1rem; margin: 0; font-family: "Plus Jakarta Sans", sans-serif;'>
                Browse and filter our custom curated database of <b>130 English and Non-English movies</b>, featuring 
                100 highly regarded classic masterpieces ("Best Movies") and 30 popular, accessible titles ("Simple Movies").
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown("<hr style='border: 0; height: 1px; background: rgba(255,255,255,0.06); margin: 0 0 25px 0;'>", unsafe_allow_html=True)

    # Load Dataset
    data_path = Path(__file__).resolve().parent.parent.parent / "data" / "movies_database.csv"
    if not data_path.exists():
        st.error(f"❌ Movie database file not found at '{data_path}'!")
        return

    try:
        df = pd.read_csv(data_path)
    except Exception as e:
        st.error(f"❌ Error loading movie dataset: {e}")
        return

    # Check database integrity
    total_movies = len(df)
    best_movies_count = len(df[df["category"] == "Best Movie"])
    simple_movies_count = len(df[df["category"] == "Simple Movie"])

    # 3-Column stats summary cards
    c_tot, c_best, c_simp = st.columns(3)
    with c_tot:
        st.markdown(
            f"""
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 15px; text-align: center;">
                <span style="font-size: 0.75rem; text-transform: uppercase; color: #9ca3af; font-weight: 700; letter-spacing: 0.5px;">Total Database Movies</span>
                <h2 style="margin: 5px 0 0 0; color: #3b82f6; font-size: 1.8rem; font-family: 'Outfit', sans-serif;">{total_movies}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )
    with c_best:
        st.markdown(
            f"""
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 15px; text-align: center;">
                <span style="font-size: 0.75rem; text-transform: uppercase; color: #9ca3af; font-weight: 700; letter-spacing: 0.5px;">Best Movies (Classics)</span>
                <h2 style="margin: 5px 0 0 0; color: #6366f1; font-size: 1.8rem; font-family: 'Outfit', sans-serif;">{best_movies_count}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )
    with c_simp:
        st.markdown(
            f"""
            <div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 15px; text-align: center;">
                <span style="font-size: 0.75rem; text-transform: uppercase; color: #9ca3af; font-weight: 700; letter-spacing: 0.5px;">Simple Movies (Popular)</span>
                <h2 style="margin: 5px 0 0 0; color: #22c55e; font-size: 1.8rem; font-family: 'Outfit', sans-serif;">{simple_movies_count}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Search and Filter Sidebar Panel using a 2-column layout (Left is Filters, Right is Results)
    col_filters, col_results = st.columns([1, 2.5])

    with col_filters:
        st.markdown(
            """
            <h3 style="color: #f8fafc; font-size: 1.1rem; border-bottom: 1px solid #1f2937; padding-bottom: 10px; margin-top: 0; margin-bottom: 15px; font-family: 'Outfit', sans-serif;">
                🔍 Searches & Filters
            </h3>
            """,
            unsafe_allow_html=True
        )

        # 1. Text Searches
        search_title = st.text_input("Search by Movie Title", value="", help="Search by part of the movie title").strip()
        search_actor = st.text_input("Search by Actor (Cast)", value="", help="Search by actor name").strip()
        search_director = st.text_input("Search by Director", value="", help="Search by director name").strip()

        # 2. Multi-select drop-downs
        all_genres = sorted(list(df["genre"].dropna().unique()))
        all_languages = sorted(list(df["language"].dropna().unique()))
        all_countries = sorted(list(df["country"].dropna().unique()))

        selected_genres = st.multiselect("Genre Filtering", options=all_genres, default=[])
        selected_languages = st.multiselect("Language Filtering", options=all_languages, default=[])
        selected_countries = st.multiselect("Country Filtering", options=all_countries, default=[])

        # 3. Numeric range Sliders
        min_rating = float(df["rating"].min())
        max_rating = float(df["rating"].max())
        rating_range = st.slider("Rating Range", min_value=min_rating, max_value=max_rating, value=(min_rating, max_rating), step=0.1)

        min_year = int(df["year"].min())
        max_year = int(df["year"].max())
        year_range = st.slider("Release Year Range", min_value=min_year, max_value=max_year, value=(min_year, max_year), step=1)

        # 4. Binary/Category filters
        st.markdown(
            """
            <span style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: 0.8rem; color: #9ca3af; font-weight: 600;">
                Category & Language Splits
            </span>
            """,
            unsafe_allow_html=True
        )

        category_option = st.radio(
            "Category Selection",
            options=["All Categories", "Best Movie Only", "Simple Movie Only"],
            index=0,
            label_visibility="collapsed"
        )

        lang_split_option = st.radio(
            "Language Split",
            options=["All Languages", "English Movies Only", "Non-English Movies Only"],
            index=0,
            label_visibility="collapsed"
        )

    with col_results:
        # Results Header Controls Row (Sorting and All-Time Best option)
        col_sort, col_best_opt = st.columns([1, 1])
        
        with col_sort:
            sort_by = st.selectbox(
                "Sort Results By",
                options=["Highest Rating first", "Latest Release Year first", "Alphabetically (A-Z)"],
                index=0
            )

        with col_best_opt:
            st.markdown("<div style='padding-top: 10px;'></div>", unsafe_allow_html=True)
            all_time_best = st.checkbox(
                "🏆 View All-Time Best Only", 
                value=False,
                help="Filters to show only the highest-rated movies in the database (Rating ≥ 8.3)"
            )

        if all_time_best:
            st.markdown(
                """
                <div style="background: rgba(234, 179, 8, 0.05); border: 1px solid rgba(234, 179, 8, 0.2); border-radius: 6px; padding: 10px 14px; margin-bottom: 15px;">
                    <span style="color: #fbbf24; font-size: 0.8rem; font-family: 'Plus Jakarta Sans', sans-serif; font-weight: 500;">
                        ⚠️ <b>Disclaimer</b>: This is a ranking filter based strictly on the highest-rated movies in this project's database (Rating &ge; 8.3), and is not an official global ranking list.
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Apply Filters
        filtered_df = df.copy()

        # Text Searches (Case insensitive substring match)
        if search_title:
            filtered_df = filtered_df[filtered_df["title"].str.contains(search_title, case=False, na=False)]
        
        if search_actor:
            filtered_df = filtered_df[filtered_df["cast"].str.contains(search_actor, case=False, na=False)]

        if search_director:
            filtered_df = filtered_df[filtered_df["director"].str.contains(search_director, case=False, na=False)]

        # Multi-select dropdown filters
        if selected_genres:
            filtered_df = filtered_df[filtered_df["genre"].isin(selected_genres)]

        if selected_languages:
            filtered_df = filtered_df[filtered_df["language"].isin(selected_languages)]

        if selected_countries:
            filtered_df = filtered_df[filtered_df["country"].isin(selected_countries)]

        # Sliders Range filters
        filtered_df = filtered_df[
            (filtered_df["rating"] >= rating_range[0]) & 
            (filtered_df["rating"] <= rating_range[1])
        ]

        filtered_df = filtered_df[
            (filtered_df["year"] >= year_range[0]) & 
            (filtered_df["year"] <= year_range[1])
        ]

        # Category splits
        if category_option == "Best Movie Only":
            filtered_df = filtered_df[filtered_df["is_best_movie"] == True]
        elif category_option == "Simple Movie Only":
            filtered_df = filtered_df[filtered_df["is_best_movie"] == False]

        # Language splits
        if lang_split_option == "English Movies Only":
            filtered_df = filtered_df[filtered_df["language"] == "English"]
        elif lang_split_option == "Non-English Movies Only":
            filtered_df = filtered_df[filtered_df["language"] != "English"]

        # All-Time Best filter (Rating >= 8.3)
        if all_time_best:
            filtered_df = filtered_df[filtered_df["rating"] >= 8.3]

        # Apply Sorting
        if sort_by == "Highest Rating first":
            filtered_df = filtered_df.sort_values(by="rating", ascending=False)
        elif sort_by == "Latest Release Year first":
            filtered_df = filtered_df.sort_values(by="year", ascending=False)
        elif sort_by == "Alphabetically (A-Z)":
            filtered_df = filtered_df.sort_values(by="title", ascending=True)

        # Render Results
        n_results = len(filtered_df)
        st.markdown(
            f"""
            <p style="color: #9ca3af; font-size: 0.9rem; font-family: 'Plus Jakarta Sans', sans-serif; margin-bottom: 15px;">
                Showing <b>{n_results}</b> matches of {total_movies} total records.
            </p>
            """,
            unsafe_allow_html=True
        )

        if n_results == 0:
            st.info("No movies match your search or filter criteria. Try adjusting the sliders or search text.")
        else:
            # Display results in beautiful dark cards
            for idx, row in filtered_df.iterrows():
                # Define pills
                cat_badge_color = "#4f46e5" if row["is_best_movie"] else "#059669"
                cat_text = "Best Movie" if row["is_best_movie"] else "Simple Movie"
                
                lang_badge_color = "#374151"
                
        if n_results == 0:
            st.info("No movies match your search or filter criteria. Try adjusting the sliders or search text.")
        else:
            # Paginated display limit in session state
            if "movie_display_limit" not in st.session_state:
                st.session_state.movie_display_limit = 10

            display_movies = filtered_df.head(st.session_state.movie_display_limit)

            # Display results in 2-column grid layout
            for i in range(0, len(display_movies), 2):
                grid_cols = st.columns(2)
                
                # First card of the pair
                with grid_cols[0]:
                    row = display_movies.iloc[i]
                    cat_badge_color = "#4f46e5" if row["is_best_movie"] else "#059669"
                    cat_text = "Best Movie" if row["is_best_movie"] else "Simple Movie"
                    lang_badge_color = "#374151"
                    card_html = f"""<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 20px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif; min-height: 310px; display: flex; flex-direction: column; justify-content: space-between;">
<div>
<div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px;">
<div>
<h4 style="margin: 0; color: #f8fafc; font-size: 1.15rem; font-family: 'Outfit', sans-serif; font-weight: 700;">
{row['title']} 
<span style="font-weight: 400; color: #64748b; font-size: 0.95rem;">({row['year']})</span>
</h4>
<p style="margin: 2px 0 0 0; color: #475569; font-size: 0.78rem; font-style: italic;">
Original Title: {row['original_title']}
</p>
</div>
<div style="display: flex; gap: 6px;">
<span style="background: {cat_badge_color}; color: #ffffff; padding: 3px 8px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; height: fit-content;">
{cat_text}
</span>
<span style="background: {lang_badge_color}; color: #9ca3af; padding: 3px 8px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; border: 1px solid #374151; height: fit-content;">
🌐 {row['language']}
</span>
</div>
</div>
<div style="display: flex; gap: 14px; margin-top: 10px; margin-bottom: 10px; flex-wrap: wrap;">
<span style="color: #fbbf24; font-weight: 700; font-size: 0.85rem;">⭐ {row['rating']:.1f}/10</span>
<span style="color: #9ca3af; font-size: 0.85rem;">🎬 {row['genre']}</span>
<span style="color: #9ca3af; font-size: 0.85rem;">📍 {row['country']}</span>
<span style="color: #9ca3af; font-size: 0.85rem;">⏱️ {row['runtime']} min</span>
</div>
<p style="margin: 0 0 12px 0; color: #cbd5e1; font-size: 0.85rem; line-height: 1.5;">
{row['description']}
</p>
</div>
<div style="border-top: 1px solid #1f2937; padding-top: 8px; font-size: 0.78rem; color: #9ca3af; display: flex; flex-direction: column; gap: 2px;">
<div><strong>Director:</strong> <span style="color: #f1f5f9;">{row['director']}</span></div>
<div><strong>Cast:</strong> <span style="color: #f1f5f9;">{row['cast']}</span></div>
</div>
</div>"""
                    st.markdown(textwrap.dedent(card_html), unsafe_allow_html=True)

                # Second card of the pair (if available)
                if i + 1 < len(display_movies):
                    with grid_cols[1]:
                        row = display_movies.iloc[i + 1]
                        cat_badge_color = "#4f46e5" if row["is_best_movie"] else "#059669"
                        cat_text = "Best Movie" if row["is_best_movie"] else "Simple Movie"
                        lang_badge_color = "#374151"
                        card_html = f"""<div style="background: #111827; border: 1px solid #1f2937; border-radius: 6px; padding: 20px; margin-bottom: 15px; font-family: 'Plus Jakarta Sans', sans-serif; min-height: 310px; display: flex; flex-direction: column; justify-content: space-between;">
<div>
<div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 8px;">
<div>
<h4 style="margin: 0; color: #f8fafc; font-size: 1.15rem; font-family: 'Outfit', sans-serif; font-weight: 700;">
{row['title']} 
<span style="font-weight: 400; color: #64748b; font-size: 0.95rem;">({row['year']})</span>
</h4>
<p style="margin: 2px 0 0 0; color: #475569; font-size: 0.78rem; font-style: italic;">
Original Title: {row['original_title']}
</p>
</div>
<div style="display: flex; gap: 6px;">
<span style="background: {cat_badge_color}; color: #ffffff; padding: 3px 8px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; height: fit-content;">
{cat_text}
</span>
<span style="background: {lang_badge_color}; color: #9ca3af; padding: 3px 8px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; border: 1px solid #374151; height: fit-content;">
🌐 {row['language']}
</span>
</div>
</div>
<div style="display: flex; gap: 14px; margin-top: 10px; margin-bottom: 10px; flex-wrap: wrap;">
<span style="color: #fbbf24; font-weight: 700; font-size: 0.85rem;">⭐ {row['rating']:.1f}/10</span>
<span style="color: #9ca3af; font-size: 0.85rem;">🎬 {row['genre']}</span>
<span style="color: #9ca3af; font-size: 0.85rem;">📍 {row['country']}</span>
<span style="color: #9ca3af; font-size: 0.85rem;">⏱️ {row['runtime']} min</span>
</div>
<p style="margin: 0 0 12px 0; color: #cbd5e1; font-size: 0.85rem; line-height: 1.5;">
{row['description']}
</p>
</div>
<div style="border-top: 1px solid #1f2937; padding-top: 8px; font-size: 0.78rem; color: #9ca3af; display: flex; flex-direction: column; gap: 2px;">
<div><strong>Director:</strong> <span style="color: #f1f5f9;">{row['director']}</span></div>
<div><strong>Cast:</strong> <span style="color: #f1f5f9;">{row['cast']}</span></div>
</div>
</div>"""
                        st.markdown(textwrap.dedent(card_html), unsafe_allow_html=True)

            # View More Button
            if n_results > st.session_state.movie_display_limit:
                st.markdown("<div style='margin-top: 15px; margin-bottom: 25px;'></div>", unsafe_allow_html=True)
                col_btn_l, col_btn_c, col_btn_r = st.columns([1.5, 1, 1.5])
                with col_btn_c:
                    if st.button("View More", key="view_more_movies", type="primary"):
                        st.session_state.movie_display_limit += 10
                        st.rerun()
