import random

movies = [
    {"title": "Inception", "genre": "Sci-Fi", "mood": "Intense", "rating": 8.8, "plot": "good"},
    {"title": "Superbad", "genre": "Comedy", "mood": "Happy", "rating": 7.6, "plot": "good"}
]

choice = input("genre, mood, rating (or press Enter for random): ").strip().lower()

matched = [m for m in movies if choice in [m["genre"].lower(), m["mood"].lower()] or (choice.replace('.', '', 1).isdigit() and m["rating"] >= float(choice))]
movie = random.choice(matched if matched else movies)

sentiment = "Positive" if any(w in movie["plot"].lower() for w in ["amazing", "hilarious", "good"]) else "Neutral"

print(f"\n {movie['title']} | Genre: {movie['genre']} | Rating: {movie['rating']}")
print(f"Overview Sentiment: {sentiment}")
