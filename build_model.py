import pandas as pd
import ast
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

movies = pd.read_csv('tmdb_5000_movies.csv')
credits = pd.read_csv('tmdb_5000_credits.csv')

# Merge both datasets on title
movies = movies.merge(credits, on='title')

# Keep only useful columns
movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
movies.dropna(inplace=True)

# Helper function to extract names from JSON-like columns
def convert(text):
    result = []
    for item in ast.literal_eval(text):
        result.append(item['name'])
    return result

movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)

# Only take top 3 cast members
def convert_cast(text):
    result = []
    counter = 0
    for item in ast.literal_eval(text):
        if counter < 3:
            result.append(item['name'])
        counter += 1
    return result

movies['cast'] = movies['cast'].apply(convert_cast)

# Get only the director's name from crew
def get_director(text):
    result = []
    for item in ast.literal_eval(text):
        if item['job'] == 'Director':
            result.append(item['name'])
            break
    return result

movies['crew'] = movies['crew'].apply(get_director)

# Convert overview to a list of words
movies['overview'] = movies['overview'].apply(lambda x: x.split())

# Remove spaces inside names (so "Sam Worthington" becomes "SamWorthington")
def remove_space(word_list):
    return [i.replace(" ", "") for i in word_list]

movies['genres'] = movies['genres'].apply(remove_space)
movies['keywords'] = movies['keywords'].apply(remove_space)
movies['cast'] = movies['cast'].apply(remove_space)
movies['crew'] = movies['crew'].apply(remove_space)

# Combine everything into one "tags" column
movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']

new_df = movies[['movie_id', 'title', 'tags']]
new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x))
new_df['tags'] = new_df['tags'].apply(lambda x: x.lower())

# Convert text into vectors
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(new_df['tags']).toarray()

# Calculate similarity between all movies
similarity = cosine_similarity(vectors)

# Save the processed data so we don't need to redo this every time
pickle.dump(new_df, open('movies.pkl', 'wb'))
pickle.dump(similarity, open('similarity.pkl', 'wb'))

print("Model built successfully!")
print(new_df.shape)