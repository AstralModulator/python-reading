import random
from collections.abc import Callable
from typing import Any
from timeit import Timer

def find_smallest(arr: list) -> int:
    """Finds the smallest element in a list"""
    smallest_i = 0
    smallest_val = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < smallest_val:
            smallest_val = arr[i]
            smallest_i = i

    return smallest_i

def selection_sort(arr: list) -> list:
    """Sorts a list in ascending order"""
    copied_arr = arr.copy()
    new_arr = []
    for i in range(len(copied_arr)):
        smallest_i = find_smallest(copied_arr)
        new_arr.append(copied_arr.pop(smallest_i))

    return new_arr

funcs = [selection_sort]
sizes = [10, 1_000]

def make_list(n: int) -> list:
    """Makes a list of numbers with n elements"""
    numbers = random.sample(range(n), n)
    return numbers

def time_per_call(func: Callable[..., Any], arr: list, repeat : int = 5) -> float:
    """Runs time and returns the result"""
    timer = Timer(lambda: func(arr))
    number, _ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best / number * 1_000_000

def benchmark():
    """Benchmarks the selection sort algorithm"""
    for size in sizes:
        arr = make_list(size)
        print(f"\nn = {size:,}")
        for func in funcs:
            print(f"{func.__name__:<25} {time_per_call(func, arr):>12.2f} micro sec per call")




if __name__ == '__main__':
    benchmark()



