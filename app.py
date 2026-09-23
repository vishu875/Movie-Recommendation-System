import pickle
import streamlit as st
import requests

# --- 1. CONFIGURATION & CSS FOR UI ---
st.set_page_config(page_title="Movie Recommender", layout="wide")

def add_bg_and_style():
    st.markdown(
        """
        <style>
        /* Main Background Image */
        .stApp {
            background-image: url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=2070&auto=format&fit=crop");
            background-attachment: fixed;
            background-size: cover;
        }

        /* Title Styling */
        h1 {
            color: #ffffff;
            text-align: center;
            font-family: 'Helvetica Neue', sans-serif;
            text-shadow: 2px 2px 4px #000000;
            background-color: rgba(0, 0, 0, 0.5);
            padding: 10px;
            border-radius: 10px;
        }

        /* Text Styling */
        p, label, .stSelectbox label {
            color: white !important;
            font-weight: bold;
            font-size: 1.1rem;
        }

        /* 3D Effect for Images on Hover */
        div[data-testid="stImage"] img {
            border-radius: 10px;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        }

        div[data-testid="stImage"] img:hover {
            transform: scale(1.05) perspective(100px); /* The 3D Zoom Effect */
            box-shadow: 0 10px 20px rgba(0, 255, 255, 0.4); /* Neon glow shadow */
            z-index: 10;
        }

        /* Customizing the Button */
        .stButton > button {
            background-color: #e50914; /* Netflix Red */
            color: white;
            border: none;
            border-radius: 5px;
            padding: 10px 24px;
            transition: all 0.3s;
        }
        .stButton > button:hover {
            background-color: #b20710;
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Apply the styles
add_bg_and_style()

# --- 2. LOGIC FUNCTIONS ---

def fetch_poster(movie_id):
    # REPLACE WITH YOUR ACTUAL API KEY BELOW
    api_key = "8265bd1679663a7ea12ac168da84d2e8" 
    url = "https://api.themoviedb.org/3/movie/{}?api_key={}&language=en-US".format(movie_id, api_key)
    
    try:
        data = requests.get(url)
        data = data.json()
        poster_path = data['poster_path']
        full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
        return full_path
    except:
        # Return a placeholder image if API fails
        return "https://via.placeholder.com/500x750?text=No+Image"

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names, recommended_movie_posters

# --- 3. APP LAYOUT ---

st.header('🎬 Movie Recommender System')

# Load Data
try:
    movies = pickle.load(open('movie_list.pkl','rb'))
    similarity = pickle.load(open('similarity.pkl','rb'))
except FileNotFoundError:
    st.error("Error: 'movie_list.pkl' or 'similarity.pkl' not found. Please ensure files are in the same folder.")
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    with st.spinner('Finding best movies...'):
        recommended_movie_names, recommended_movie_posters = recommend(selected_movie)
        
        # Using columns to display results
        cols = st.columns(5)
        
        for i in range(5):
            with cols[i]:
                # Display text with white color forced by CSS
                st.caption(recommended_movie_names[i]) 
                st.image(recommended_movie_posters[i])