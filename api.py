from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get("/hello")
def hello_world():
    return {"hello": "world"}

class Movie:
    def __init__(self, movieId, title, genres):
        self.movieId = movieId
        self.title = title
        self.genres = genres


@app.get("/movies")
def get_movies():
    df = pd.read_csv("movies.csv")
    movies = []
    for _, row in df.iterrows():
        movie = Movie(row["movieId"], row["title"], row["genres"])
        movies.append(movie.__dict__)
    return movies


class Link:
    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = movieId
        self.imdbId = imdbId
        self.tmdbId = tmdbId


@app.get("/links")
def get_links():
    df = pd.read_csv("links.csv")
    links = []
    for _, row in df.iterrows():
        link = Link(row["movieId"], row["imdbId"], row.get("tmdbId"))
        links.append(link.__dict__)
    return links


class Rating:
    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.rating = rating
        self.timestamp = timestamp


@app.get("/ratings")
def get_ratings():
    df = pd.read_csv("ratings.csv")
    ratings = []
    for _, row in df.iterrows():
        r = Rating(row["userId"], row["movieId"], row["rating"], row["timestamp"])
        ratings.append(r.__dict__)
    return ratings


class Tag:
    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = userId
        self.movieId = movieId
        self.tag = tag
        self.timestamp = timestamp


@app.get("/tags")
def get_tags():
    df = pd.read_csv("tags.csv")
    tags = []
    for _, row in df.iterrows():
        t = Tag(row["userId"], row["movieId"], row["tag"], row["timestamp"])
        tags.append(t.__dict__)
    return tags
