# app.py
import streamlit as st
import pickle
import requests
from dotenv import load_dotenv
import os

# ==================================================
# LOAD ENVIRONMENT VARIABLES
# ==================================================

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

if not API_KEY:
    st.error("TMDB_API_KEY not found in .env file")
    st.stop()

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# ==================================================
# LOAD DATA
# ==================================================

try:
    movies = pickle.load(open("movie_list.pkl", "rb"))
    similarity = pickle.load(open("similarity.pkl", "rb"))
except FileNotFoundError:
    st.error("movie_list.pkl or similarity.pkl not found.")
    st.stop()

# ==================================================
# FUNCTIONS
# ==================================================

def fetch_poster(movie_id):
    """
    Fetch movie poster from TMDB API
    """

    try:

        url = (
            f"https://api.themoviedb.org/3/movie/"
            f"{movie_id}?api_key={API_KEY}"
        )

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return (
                "https://image.tmdb.org/t/p/w500"
                + poster_path
            )

        return None

    except Exception:
        return None


def recommend(movie):
    """
    Recommend top 5 similar movies
    """

    movie_index = movies[
        movies["title"] == movie
    ].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for item in movie_list:

        movie_id = movies.iloc[item[0]].movie_id

        recommended_movies.append(
            movies.iloc[item[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_posters

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("📌 About")

st.sidebar.info("""
This recommendation system uses:

• Natural Language Processing (NLP)

• CountVectorizer

• Cosine Similarity

• Content-Based Filtering

• TMDB Movie Metadata

Built with Python & Streamlit.
""")

st.sidebar.markdown("---")

st.sidebar.write("### Tech Stack")

st.sidebar.write("""
- Python
- Pandas
- Scikit-Learn
- Streamlit
- TMDB API
""")

# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div style="text-align:center;padding:20px;">
    <h1>🎬 CineMatch AI</h1>
    <h3 style="color:gray;">
        Discover Movies You'll Love
    </h3>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ==================================================
# MOVIE SELECTOR
# ==================================================

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    selected_movie = st.selectbox(
        "🎥 Select a Movie",
        movies["title"].values
    )

    recommend_btn = st.button(
        "🍿 Recommend Movies",
        use_container_width=True
    )

# ==================================================
# RECOMMENDATIONS
# ==================================================

if recommend_btn:

    with st.spinner(
        "Finding great movies for you..."
    ):

        movie_names, posters = recommend(
            selected_movie
        )

    st.markdown("---")

    st.subheader(
        f"🎯 Movies Similar to '{selected_movie}'"
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    columns = [
        col1,
        col2,
        col3,
        col4,
        col5
    ]

    for idx, col in enumerate(columns):

        with col:

            if posters[idx]:
                st.image(
                    posters[idx],
                    width=220
                )

            st.markdown(
                f"""
                <div style="text-align:center;">
                    <b>{movie_names[idx]}</b>
                </div>
                """,
                unsafe_allow_html=True
            )

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")


