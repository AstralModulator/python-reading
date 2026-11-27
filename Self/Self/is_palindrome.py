from timeit import Timer
from collections.abc import Callable

test_data = {
    "MALAYALAM": True,
    "amanaplanacanalpanama": True,  # "a man a plan a canal panama"
    "abcdba": False,
    "AB": False,
}

def is_palindrome(s: str) -> bool:
    """Checks if the input string is a palindrome

        >>> all(is_palindrome(key) == value for key, value in test_data.items())
        True
    """
    s = s.lower().replace(' ','')
    start_i = 0
    end_i = len(s) - 1
    while end_i > start_i:
        if s[start_i] != s[end_i]:
            return False
        start_i += 1
        end_i -= 1
    return True

def is_palindrome_traversal(s: str) -> bool:
    """
        Checks if the input string is a palindrome

        >>> all(is_palidnrome_traversal(key) == value for key, value in test_data.items())
        True
    """
    s = s.lower().replace(' ','')
    n = len(s)
    end = n // 2
    return all(s[i] == s[n - i -1] for i in range(end))

def is_palindrome_fastest(s: str) -> bool:
    """
        Checks if the input string is a palindrome.

        >>> all(is_palindrome_fastest(key) == value for key, value in test_data.items())
    """
    s = s.lower().replace(' ','')
    return s == s[::-1]

def is_palidnrome_recurrsive(s: str) -> bool:
    """
        Checks if the input string is a palindrome.
        
        >>> all(is_palidnrome_recurrsive(key) == value for key, value in test_data.items())
    """
    if len(s) <= 1:
        return True
    if s[0] == s[-1]:
        return is_palidnrome_recurrsive(s[1:-1])
    return False

funcs = [is_palindrome_fastest, is_palidnrome_recurrsive, is_palindrome_traversal, is_palindrome]

def time_per_call(func: Callable[..., str], arg: str, repeat: int = 5):
    timer = Timer(lambda: func(arg))
    number,_ = timer.autorange()
    best = min(timer.repeat(number = number, repeat = repeat))
    return best/number * 1_000_000

def benchmark():
    for key in test_data.keys():
        for func in funcs:
            print(f"{func.__name__:<25} took {time_per_call(func, key):>12.2f} micro sec per call")

if __name__ == "__main__":
    for key, value in test_data.items():
        for func in funcs:
            assert func(key) == value, f"{func.__name__} failed at {key} : {value} pair"

    benchmark()



