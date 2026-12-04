import streamlit as st
import pickle
import pandas as pd
import requests
import time
from concurrent.futures import ThreadPoolExecutor
import gzip
#----------------------------------------------------------------------------
@st.cache_data(ttl=86400, show_spinner=False)
def fetch_poster(movie_id, api_key):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    for attempt in range(3):
        try:
            response = requests.get(
                url,
                params={
                    "api_key": api_key,
                    "language": "en-US"
                },
                timeout=15
            )

            if response.status_code == 404:
                return None

            if response.status_code in [429, 500, 502, 503, 504]:
                if attempt < 2:
                    time.sleep(1.5 * (attempt + 1))
                    continue

            response.raise_for_status()

            poster_path = response.json().get("poster_path")

            if poster_path:
                return "https://image.tmdb.org/t/p/w500" + poster_path

            return None

        except requests.exceptions.RequestException:
            if attempt == 2:
                raise

            time.sleep(1.5 * (attempt + 1))


def safe_fetch_poster(movie_id, api_key):
    try:
        return fetch_poster(movie_id, api_key)
    except requests.exceptions.RequestException as e:
        print(f"Poster request failed for {movie_id}: {e}")
        return None

 #-------------------------------------------------------------------------------- 

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    movie_ids = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        movie_ids.append(
            movies.iloc[i[0]]['movie_id']
        )

    api_key = st.secrets["TMDB_API_KEY"]

    with ThreadPoolExecutor(max_workers=5) as executor:
        recommended_movies_posters = list(
            executor.map(
                lambda movie_id: safe_fetch_poster(movie_id, api_key),
                movie_ids
            )
        )

    return recommended_movies, recommended_movies_posters

@st.cache_resource
def load_data():

    with open('movie_dict.pkl', 'rb') as f:
        movies_dict = pickle.load(f)

    movies = pd.DataFrame(movies_dict)

    with gzip.open('similarity.pkl.gz', 'rb') as f:
        similarity = pickle.load(f)

    return movies, similarity


movies, similarity = load_data()

st.title('Movie Recommender System')
selected_movie_name = st.selectbox('Select a movie',movies['title'].values)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.image(
                posters[i] if posters[i] else "https://placehold.co/300x450?text=No+Poster",
                use_container_width=True
            )
            st.caption(names[i])