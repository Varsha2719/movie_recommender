import streamlit as st
import pickle
import pandas as pd
import ast
import random

st.set_page_config(page_title="Movie Recommender", layout="wide", page_icon="🎬")

# ---------------- LOAD DATA ----------------
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Load original CSV again for extra details (overview, rating, genres, release date)
details_df = pd.read_csv('tmdb_5000_movies.csv')
details_df = details_df[['id', 'title', 'overview', 'vote_average', 'release_date', 'genres']]

def genre_names(text):
    try:
        return [g['name'] for g in ast.literal_eval(text)]
    except:
        return []

details_df['genre_list'] = details_df['genres'].apply(genre_names)

PLACEHOLDER = "https://via.placeholder.com/300x450.png?text=No+Poster"

# ---------------- HELPER FUNCTIONS ----------------
def get_movie_details(title):
    row = details_df[details_df['title'] == title]
    if not row.empty:
        return row.iloc[0]
    return None

def recommend(movie_title, count=5):
    movie_index = movies[movies['title'] == movie_title].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:count+1]

    recommended = []
    for i in movie_list:
        rec_title = movies.iloc[i[0]].title
        recommended.append(rec_title)
    return recommended

def common_tags(movie1, movie2):
    tags1 = set(movies[movies['title'] == movie1]['tags'].values[0].split())
    tags2 = set(movies[movies['title'] == movie2]['tags'].values[0].split())
    common = tags1.intersection(tags2)
    return list(common)[:5]

# ---------------- SIDEBAR ----------------
st.sidebar.header("Filters")
all_genres = sorted(set(g for sublist in details_df['genre_list'] for g in sublist))
selected_genre = st.sidebar.selectbox("Filter by Genre (optional)", ["All Genres"] + all_genres)

rec_count = st.sidebar.slider("Number of recommendations", 3, 10, 5)

if selected_genre != "All Genres":
    filtered_titles = details_df[details_df['genre_list'].apply(lambda x: selected_genre in x)]['title'].values
    movie_list_options = [m for m in movies['title'].values if m in filtered_titles]
    if not movie_list_options:
        movie_list_options = list(movies['title'].values)
else:
    movie_list_options = list(movies['title'].values)

if st.sidebar.button("🎲 Surprise Me (Random Movie)"):
    st.session_state['selected_movie'] = random.choice(movies['title'].values)

if 'selected_movie' not in st.session_state:
    st.session_state['selected_movie'] = movie_list_options[0]

# ---------------- MAIN TITLE ----------------
st.title("🎬 Movie Recommendation System")
st.markdown("Select a movie you like, and get similar movie recommendations with details.")

default_index = 0
if st.session_state['selected_movie'] in movie_list_options:
    default_index = movie_list_options.index(st.session_state['selected_movie'])

selected_movie = st.selectbox("Choose a movie", movie_list_options, index=default_index)

# ---------------- SELECTED MOVIE DETAILS ----------------
details = get_movie_details(selected_movie)
if details is not None:
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image(PLACEHOLDER, width=200)
    with col2:
        st.subheader(selected_movie)
        st.write(f"⭐ **Rating:** {details['vote_average']}/10")
        st.write(f"📅 **Release Date:** {details['release_date']}")
        st.write(f"🎭 **Genres:** {', '.join(details['genre_list'])}")
        st.write(f"📝 **Overview:** {details['overview']}")

st.divider()

# ---------------- RECOMMEND BUTTON ----------------
if st.button("Recommend"):
    recommendations = recommend(selected_movie, rec_count)
    st.subheader(f"Movies similar to '{selected_movie}':")

    cols = st.columns(5)
    for idx, rec_title in enumerate(recommendations):
        with cols[idx % 5]:
            st.image(PLACEHOLDER, use_container_width=True)
            st.write(f"**{rec_title}**")
            rec_details = get_movie_details(rec_title)
            if rec_details is not None:
                st.caption(f"⭐ {rec_details['vote_average']}/10")
            shared = common_tags(selected_movie, rec_title)
            if shared:
                st.caption(f"Why: {', '.join(shared)}")

st.divider()

# ---------------- TOP RATED MOVIES ----------------
st.subheader("🏆 Top Rated Movies")
top_rated = details_df.sort_values('vote_average', ascending=False).head(10)
cols2 = st.columns(5)
for idx, row in enumerate(top_rated.itertuples()):
    with cols2[idx % 5]:
        st.image(PLACEHOLDER, use_container_width=True)
        st.write(f"**{row.title}**")
        st.caption(f"⭐ {row.vote_average}/10")