from collections.abc import Callable
from timeit import Timer
from collections import defaultdict
import random
import string
from collections import Counter

def check_anagrams(first_string: str, second_string: str) -> bool:
    """
        Checks if the two strings are anagrams

        >>> check_anagrams('Listen', 'Silent')
        True
    """

    first_string = first_string.lower().replace(' ','')
    second_string = second_string.lower().replace(' ','')
    if len(first_string) != len(second_string):
        return False
    counter : defaultdict[str, int] = defaultdict(int)
    for char, char_1  in zip(first_string, second_string):
        counter[char] += 1 
        counter[char_1] -= 1 
    return all(_ == 0 for _ in counter.values())

def check_anagrams_sort(first_string: str, second_string: str) -> bool:
    """
        Checks if the two strings are anagrmas 
        
        >>> check_anagrams_sort('Listen', 'Silent')
        True
    """
    
    first_string = first_string.lower().replace(' ','')
    second_string = second_string.lower().replace(' ','')
    if len(first_string) != len(second_string):
        return False
    return sorted(first_string) == sorted(second_string)

def check_anagrams_counter(first_string: str, second_string: str) -> bool:
    """
        Checks if the two strings are anagrmas.

        >>> check_anagrams_counter('Listen', 'Silent')
        True
    """
    first_string = first_string.lower().replace(' ','')
    second_string = second_string.lower().replace(' ','')
    if len(first_string) != len(second_string):
        return False
    return Counter(first_string) == Counter(second_string)

funcs = [check_anagrams_counter, check_anagrams_sort, check_anagrams]
sizes = [1_000, 10_000, 100_000]

def make_anagrams(size: int) -> tuple[str, str]:
    """Makes anagram pairs"""
    a = random.choices(string.ascii_lowercase, k = size)
    b = a.copy()
    random.shuffle(b)
    return str(a), str(b)

def make_cases(size: int) -> dict[str, tuple[str, str, bool]]:
    """Makes cases for benchmark"""
    a, b = make_anagrams(size)
    other = 'a' if b[-1] != a else 'b'
    return {
        'Anagrams' : (a, b, True),
        'Different Length' : (a, b + other, False),
        'Not Anagrmas' : (a, b[:-1] + other, False)
    }

def time_per_call(func: Callable[str, str], *args : str, repeat: int = 5) -> float:
    """Times the function operation time per call"""
    timer = Timer(lambda: func(*args))
    number,_ = timer.autorange()
    best = min(timer.repeat(number = number, repeat = repeat))
    return best / number * 1_000_000



def benchmark():
    """Benchmarks the programm"""
    for size in sizes:
        for case, (a, b, result) in make_cases(size).items():
            print(f"n = {size:,}, Case = {case}")
            for func in funcs:
                print(f"{func.__name__:<25} took {time_per_call(func, a, b):>12.2f} micro sec per call")


if __name__ == '__main__':
    import doctest
    doctest.testmod()

    for size in sizes:
        for case, (a, b, result) in make_cases(size).items():
            for func in funcs:
                assert func(a, b) == result, f"{func.__name__} failed at {case}"
    benchmark()



    
            






