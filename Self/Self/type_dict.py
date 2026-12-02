from typing import TypedDict, Unpack


class Movie(TypedDict, extra_items=str):
    name: str
    age: int


def f_name(**kwargs: Unpack[Movie]):
    pass


f_name(name="Dip Kiran Limbu", age=18)
