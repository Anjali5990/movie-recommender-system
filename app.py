
import pickle
import streamlit as st
import requests
import pandas as pd
import time
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

def create_session_with_retries():
    """Create a requests session with retry strategy."""
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

def fetch_poster(movie_id):
    """Fetches the movie poster URL from TMDB API with retry logic."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    
    try:
        session = create_session_with_retries()
        response = session.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        
        if poster_path:
            full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
            return full_path
        else:
            return "https://placehold.co/500x750/333/FFFFFF?text=Poster+Not+Found"
            
    except requests.exceptions.RequestException as e:
        st.warning(f"Could not fetch poster for movie ID {movie_id}: {str(e)[:50]}...")
        return "https://placehold.co/500x750/666/FFFFFF?text=Connection+Error"
    
    except Exception as e:
        st.warning(f"Unexpected error for movie ID {movie_id}: {str(e)[:50]}...")
        return "https://placehold.co/500x750/666/FFFFFF?text=Error+Loading"

def recommend(movie):
    """Recommends 5 similar movies based on the selected movie."""
    try:
        index = movies[movies['title'] == movie].index[0]
    except IndexError:
        st.error("Movie not found in the dataset. Please select another one.")
        return [], [], [], []
        
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_movie_names = []
    recommended_movie_posters = []
    recommended_movie_years = []
    recommended_movie_ratings = []

    # Add a progress bar for poster fetching
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i, (idx, distance) in enumerate(distances[1:6]):
        movie_id = movies.iloc[idx].movie_id
        
        status_text.text(f"Fetching poster {i+1}/5...")
        poster_url = fetch_poster(movie_id)
        
        recommended_movie_posters.append(poster_url)
        recommended_movie_names.append(movies.iloc[idx].title)
        recommended_movie_years.append(movies.iloc[idx].year)
        recommended_movie_ratings.append(movies.iloc[idx].vote_average)
        
        progress_bar.progress((i + 1) / 5)
        time.sleep(0.5)  # Small delay to avoid rate limiting

    progress_bar.empty()
    status_text.empty()
    
    return recommended_movie_names, recommended_movie_posters, recommended_movie_years, recommended_movie_ratings

st.set_page_config(layout="wide")
st.header('Movie Recommender System Using Machine Learning')

# Load the data files
try:
    movies_dict = pickle.load(open('artifacts/movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
    import bz2
    similarity = pickle.load(bz2.open('artifacts/similarity.pkl.bz2', 'rb'))
except FileNotFoundError:
    st.error("Model files not found. Please run the data processing notebook first.")
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    with st.spinner('Finding recommendations...'):
        recommended_movie_names, recommended_movie_posters, recommended_movie_years, recommended_movie_ratings = recommend(selected_movie)
    
    if recommended_movie_names:
        cols = st.columns(5)
        for i, col in enumerate(cols):
            with col:
                st.text(recommended_movie_names[i])
                st.image(recommended_movie_posters[i])
                # Ensure year is an integer before displaying
                year = recommended_movie_years[i]
                if pd.notna(year):
                    st.caption(f"Year: {int(year)}")
                else:
                    st.caption("Year: N/A")
                
                rating = recommended_movie_ratings[i]
                st.caption(f"Rating: {rating:.1f} ⭐")