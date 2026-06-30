import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample movie dataset
movies = {
    "Movie": [
        "Avengers",
        "Iron Man",
        "Spider-Man",
        "Batman",
        "Superman",
        "Titanic",
        "The Notebook",
        "Interstellar",
        "Inception",
        "The Martian"
    ],
    "Genre": [
        "Action Superhero Sci-Fi",
        "Action Superhero Sci-Fi",
        "Action Superhero Adventure",
        "Action Superhero Crime",
        "Action Superhero Fantasy",
        "Romance Drama",
        "Romance Drama",
        "Sci-Fi Adventure Drama",
        "Sci-Fi Thriller Action",
        "Sci-Fi Adventure"
    ]
}

# Create DataFrame
df = pd.DataFrame(movies)

# Convert text into vectors
cv = CountVectorizer()
count_matrix = cv.fit_transform(df["Genre"])

# Calculate similarity
similarity = cosine_similarity(count_matrix)

# Recommendation function
def recommend(movie_name):
    if movie_name not in df["Movie"].values:
        print("Movie not found!")
        return

    movie_index = df[df["Movie"] == movie_name].index[0]

    distances = list(enumerate(similarity[movie_index]))

    # Sort by similarity score
    distances = sorted(distances, key=lambda x: x[1], reverse=True)

    print(f"\nRecommended movies for '{movie_name}':\n")

    count = 0
    for i in distances[1:]:
        print(df.iloc[i[0]]["Movie"])
        count += 1
        if count == 5:
            break

# User Input
movie = input("Enter a movie name: ")
recommend(movie)