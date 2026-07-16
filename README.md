# 🎬 Movie Recommendation System

A content-based movie recommendation web app built with Python, scikit-learn, and Streamlit. Select any movie and instantly get similar movie suggestions based on genre, cast, crew, and plot.

---

## 📌 Overview

This project analyzes the TMDB 5000 Movie Dataset to build a content-based recommendation engine. Instead of relying on user ratings history, it looks at each movie's actual content — overview, genres, keywords, cast, and director — to find and recommend similar titles using cosine similarity.

---

## ✨ Features

- Movie Search & Recommend — select any movie and get similar titles instantly
- Genre Filter — narrow the movie list down to a specific genre
- Adjustable Recommendation Count — slider to get 3–10 recommendations
- Movie Details — rating, release date, genres, and overview for the selected movie
- "Why Recommended" — shows shared tags/features between the selected movie and each recommendation
- 🎲 Surprise Me — get a random movie suggestion
- 🏆 Top Rated Movies — a ranked list of the highest-rated movies in the dataset

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| Machine Learning | scikit-learn (CountVectorizer, cosine_similarity) |
| Data Handling | Pandas |
| Web Framework | Streamlit |
| Model Storage | Pickle |
| Dataset | TMDB 5000 Movie Dataset (Kaggle) |

---

## 🧠 How It Works

1. The movies.csv and credits.csv datasets are merged on movie title.
2. Genres, keywords, cast (top 3), and director are extracted from JSON-like columns.
3. All of this, plus the movie overview, is combined into a single tags field per movie.
4. CountVectorizer converts the tags into numerical vectors (top 5000 words, English stop words removed).
5. cosine_similarity computes how similar every movie is to every other movie.
6. The processed data and similarity matrix are saved with pickle so the app loads instantly.
7. The Streamlit app looks up the most similar movies to whichever one the user selects.

---

## 📂 Project Structure

movie_recommender/
├── explore.py               (Initial data exploration script)
├── build_model.py           (Data cleaning, vectorization, similarity model)
├── app.py                   (Main Streamlit dashboard application)
├── tmdb_5000_movies.csv     (Movie metadata dataset)
├── tmdb_5000_credits.csv    (Cast and crew dataset)
├── movies.pkl               (Saved processed movie data)
└── similarity.pkl           (Saved similarity matrix)

---

## 🚀 How to Run Locally

1. Clone this repository
   git clone https://github.com/Varsha2719/movie-recommender.git
   cd movie-recommender

2. Install the required libraries
   pip install pandas scikit-learn streamlit

3. Build the recommendation model (only needs to be run once)
   python build_model.py

4. Run the app
   streamlit run app.py

5. Open the link shown in the terminal (usually http://localhost:8501) in your browser.

---

## 🔮 Future Scope

- Integrating a movie poster and trailer API for a richer visual experience
- Adding collaborative filtering based on user ratings for hybrid recommendations
- Supporting multi-movie input for combined recommendations
- Public deployment on Streamlit Community Cloud

---

## 👩‍💻 Author

Varsha Gangwar