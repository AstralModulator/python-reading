#This is for testing sorting algortihms performance
from timeit import Timer
from collections.abc import Callable
import random

def selection_sort(arr: list) -> list:
    """Sorts the given array using selection sort algorithm."""
    copied_arr = arr.copy()
    new_arr = []
    for _ in range(len(arr)):
        new_arr.append(copied_arr.pop(smallest_index(copied_arr)))
    return new_arr

def smallest_index(arr: list) -> int:
    """Finds the index of the smallest element in the array"""

    smallest = arr[0]
    smallest_i = 0 
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_i = i
    return smallest_i


def quicksort(arr: list) -> list:
    """Sorts the given array using quicksort algorithm"""
    if len(arr) <= 1:
        return arr
    if len(arr) == 2:
        return arr if arr[0] < arr[1] else list(reversed(arr))
    pivot = arr[random.choice(range(len(arr)))]
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    larger = [x for x in arr if x > pivot]
    return quicksort(smaller) + equal + quicksort(larger)

funcs = [selection_sort, quicksort]
sizes = [10, 10_000, 100_000]

def make_arrrays(size: int) -> list:
    """Makes array of numbers of the desired size"""
    arr = random.sample(range(size), size)
    return arr

def time_per_call(func: Callable[..., list], arr: list, repeat: int = 5) -> float:
    """Measures time per call for each function"""
    timer = Timer(lambda: func(arr))
    number, _ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best / number * 1_000_000

def benchmark():
    """Benchmarks each Sorting alogorithms/functions"""
    
    for size in sizes:
        arr = make_arrrays(size)
        print("n = {0:,}".format(size))
        for func in funcs:
            print(f"{func.__name__:<25} took {time_per_call(func, arr):>12.2f} micro sec per call.")


if __name__ == '__main__':
    benchmark()
    


