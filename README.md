# Movie Recommender System

A content-based movie recommendation system built using machine learning that suggests similar movies based on various features like genre, director, cast, and overview.

## Features

- Content-Based Filtering: Recommends movies similar to the selected movie
- Movie Posters: Displays actual movie posters using TMDB API
- Interactive UI: User-friendly Streamlit web interface
- Movie Details: Shows release year, ratings, and overview
- Fast Recommendations: Instant recommendations using pre-computed similarity matrix

## Tech Stack

- Frontend: Streamlit
- Backend: Python
- Machine Learning: Scikit-learn, Cosine Similarity
- Data Processing: Pandas, NumPy, NLTK
- API Integration: TMDB API for movie posters

## Usage Examples

### Recommendation for "Avatar"

### Recommendation for "Pirates of the Caribbean"

### Recommendation for "The Dark Knight Rises"

## Installation

1. Clone the repository:
```
git clone https://github.com/Anjali5990/movie-recommender-system.git
cd movie-recommender-system
```

2. Install dependencies:
```
pip install -r requirements.txt
```

3. Run the application:
```
streamlit run app.py
```
