from timeit import Timer

def binary_search(arr: list[int], target: int) -> int:
    """
    Performs a binary search over a list of numbers.
    :param arr: list of numbers
    :param target: number to be searched
    :return: position of the target number

    >>> binary_search([10, 20, 30, 40, 50, 60, 70, 80, 90], 10)
    0
    """
    low = 0
    high = len(arr) - 1
    while low <= high:
        guess = (low + high) // 2
        guess = arr[guess]
        if arr[guess] == target:
            return guess
        elif guess < target:
            low = guess + 1
        else:
            high = guess - 1

    return None

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
functions = [binary_search]

def make_cases(n: int) -> dict[str, tuple[int, int]]:


def time_per_call(func, arr: list[int], target: int, repeat: int = 5):
    timer = Timer(lambda: func(arr, target))
    number,_ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best/number * 1_000_000



def benchmark() -> None:
    for func in functions:
        print(f"{func.__name__:<25} {time_per_call(func, arr, 10):>12.2f} microseconds per call")



if __name__ == "__main__":
    benchmark()