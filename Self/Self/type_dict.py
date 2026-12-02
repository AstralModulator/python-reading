from typing import TypedDict


class Movie(TypedDict):
    name: str
    age: int


class RatedMovie(Movie):
    rate: int


m2: RatedMovie = {"name": "Dip Kiran Limbu", "age": 19, "rate": 10}
m1: Movie = m2
