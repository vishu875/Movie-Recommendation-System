# 🎬 Movie Recommendation System

A Movie Recommendation System built using Python and Streamlit that recommends similar movies based on the movie selected by the user. It uses a precomputed similarity matrix to provide personalized movie suggestions along with their posters.

## ✨ Features

- Select your favorite movie from a dropdown menu.
- Get 5 similar movie recommendations.
- Display movie posters using TMDB API.
- Interactive and user-friendly interface.
- Netflix-inspired UI design.
- Automatic poster fetching for recommended movies.

## 🛠️ Tech Stack

- **Python** – Backend logic
- **Streamlit** – Web application interface
- **Pandas** – Data manipulation
- **Requests** – API requests
- **Pickle** – Loading preprocessed movie data and similarity matrix
- **TMDB API** – Fetching movie posters

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── movie_list.pkl
├── similarity.pkl
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to Project Directory

```bash
cd Movie-Recommendation-System
```

### 3. Install Required Libraries

```bash
pip install streamlit pandas requests
```

### 4. Run the Application

```bash
streamlit run app.py
```

## 🔍 How It Works

1. The application loads movie data from `movie_list.pkl`.
2. It loads the precomputed similarity matrix from `similarity.pkl`.
3. The user selects a movie from the dropdown menu.
4. The system finds the selected movie in the dataset.
5. It calculates recommendations using the precomputed similarity scores.
6. The top 5 similar movies are selected.
7. TMDB API fetches the posters of recommended movies.
8. The recommended movies and their posters are displayed on the screen.

## 🔑 API Integration

This project uses the **TMDB API** to fetch movie posters.

The API is used to retrieve poster images based on movie IDs.

Make sure to configure your own TMDB API key before running the application.

## 📌 Requirements

- Python 3.x
- Streamlit
- Pandas
- Requests
- Movie dataset pickle files (`movie_list.pkl` and `similarity.pkl`)
- Internet connection for fetching movie posters

## 🚀 Future Improvements

- Add movie ratings and descriptions.
- Add genre-based filtering.
- Improve recommendation accuracy.
- Add user login and personalized recommendations.
- Deploy the application online.

## 👨‍💻 Author

**Vishal Kumar**

