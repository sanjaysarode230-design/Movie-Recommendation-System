# Movie Recommender System

A content-based movie recommendation application built using Python, Machine Learning and Streamlit.

## Features

- Select a movie from a dropdown.
- Get five movie recommendations based on similarity.
- Display movie posters using the TMDB API.
- Handle missing posters and temporary API failures.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- TMDB API

## How It Works

This project uses content-based filtering.

1. Movie metadata is collected and processed.
2. CountVectorizer converts movie metadata into numerical feature vectors.
3. Cosine similarity measures the similarity between movies.
4. The application recommends five movies with the highest similarity scores.
5. TMDB API retrieves movie posters.

## Project Structure

```text
Movie-Recommender-System/
├── app.py
├── movie_dict.pkl
├── similarity.pkl.gz
├── movie-recommender-system.ipynb
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd movie-recommender-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` and add:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

Run the application:

```bash
streamlit run app.py
```

## Dataset

TMDB 5000 Movie Dataset:

https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

## Attribution

Movie metadata was sourced from the TMDB 5000 Movie Dataset.

Movie posters are retrieved using the TMDB API.

This product uses the TMDB API but is not endorsed or certified by TMDB.

https://www.themoviedb.org/

## Security

The TMDB API key is stored using Streamlit secrets and must never be committed to GitHub.