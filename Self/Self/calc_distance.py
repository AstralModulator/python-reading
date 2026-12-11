"""
Calculates distance between vectors.
"""

import math


def calc_distance(cordinate_one: tuple[int], cordinate_two: tuple[int]) -> float:
    """
    Calculates the distance between given amount of vectors.
    """
    distance = 0
    for x1, x2 in zip(cordinate_one, cordinate_two):
        distance += (x2 - x1) ** 2
    return math.sqrt(distance)
