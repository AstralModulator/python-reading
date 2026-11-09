from collections.abc import Callable
from timeit import Timer
import random

def find_smallest_index(arr: list) -> int:
    """
    Finds the index of the smallest element in an array.

    :param arr: Input array
    :return: Index of the smallest element
    """

    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i

    return smallest_index

def selection_sort(arr: list) -> list:
    """
    Sorts the given array and returns the sorted array.

    :param arr: Array to be sorted
    :return: Sorted array
    """

    copied_arr = arr.copy()
    sorted_arr = []
    for i in range(0, len(arr)):
        smallest_index = find_smallest_index(copied_arr)
        sorted_arr.append(copied_arr.pop(smallest_index))

    return sorted_arr

sizes = [10, 1_000]
funcs = [selection_sort]

def make_array(n: int) -> list:
    """Makes an array with n elements."""
    arr = list(random.choices(range(n), k=n))
    return arr


def timer_per_call(func : [..., Callable], arr: list, repeat: int = 5) -> float | int:
    """

    Calculates the time taken to perform the given function and repeats it for a specified number of times.
    """
    timer = Timer(lambda: func(arr))
    number, _ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best / number * 1_000_000

def benchmark():
    """
    Benchmarks the selection_sort algorithm.

    :return: None
    """

    for size in sizes:
        arr = make_array(size)
        print(f"n = {size:,}")
        for func in funcs:
            print(f"{func.__name__:<25} {timer_per_call(func, arr):>12.2f} micro sec per call")


if __name__ == '__main__':
    benchmark()
