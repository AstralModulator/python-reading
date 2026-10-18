from timeit import Timer
from collections import defaultdict
from collections import Counter
import random
import string


def check_anagrams(first_string: str, second_string: str) -> bool:
    """
    Check if two strings are anagrams.
    :param first_string: First Input String
    :param second_string: Second Input String
    :return: Return True if the two strings are anagrams

    >>> check_anagrams('Listen', 'Silent')
    True

    >>> check_anagrams('This is A String', 'Is this a String')
    True

    >>> check_anagrams('Hey Kid', 'Hey I dont know')
    False
    """

    first_string = first_string.replace(' ','').lower()
    second_string = second_string.replace(' ','').lower()

    if len(first_string) != len(second_string):
        return False

    count : defaultdict[str, int] = defaultdict(int)

    for a, b in zip(first_string, second_string):
        count[a] += 1
        count[b] -= 1

    return all(_count == 0 for _count in count.values())


def check_anagrams_sorted(first_string: str, second_string: str) -> bool:
    """
    Check if two strings are anagrams.
    :param first_string: First Input String
    :param second_string: Second Input String
    :return: Return True if the two strings are anagram

    >>> check_anagrams_sorted('Listen', 'Silent')
    True

    >>> check_anagrams_sorted('This is A String', 'Is this a String')
    True

    >>> check_anagrams_sorted('Hey Kid', 'Hey I dont know')
    False
    """

    first_string = first_string.replace(' ', '').lower()
    second_string = second_string.replace(' ', '').lower()

    if len(first_string) != len(second_string):
        return False

    return sorted(first_string) == sorted(second_string)

def check_anagrams_counter(first_string: str, second_string: str) -> bool:
    """
    Check if two strings are anagrams.
    :param first_string: First Input String
    :param second_string: Second Input String
    :return: Return True if the two strings are anagrams

    >>> check_anagrams_counter('Listen', 'Silent')
    True

    >>> check_anagrams_counter('This is A String', 'Is this a String')
    True

    >>> check_anagrams_counter('Hey Kid', 'Hey I dont know')
    False
    """

    first_string = first_string.replace(' ', '').lower()
    second_string = second_string.replace(' ', '').lower()

    if len(first_string) != len(second_string):
        return False

    return Counter(first_string) == Counter(second_string)

sizes = [10, 1_000, 100_000]
functions = [check_anagrams, check_anagrams_sorted, check_anagrams_counter]

def make_anagram_pair(n: int) -> tuple[str, str]:
    char = random.choices(string.ascii_lowercase, k = n)
    shuffled = char[:]
    random.shuffle(shuffled)
    return ''.join(char), ''.join(shuffled)

def make_cases(n: int) -> dict[str, tuple[str, str, bool]]:
    """Each case: (first string, second string, expected answer)."""
    a, b = make_anagram_pair(n)
    other = "a" if b[-1] != "a" else "b"
    return {
        "anagram" : (a, b, True),
        "same length not anagram" : (a, b[:-1] + other, False),
        "different length" : (a, b[:-1], False)
    }

def time_per_call(func, *args, repeat: int = 5) -> float:
    """Best time in microseconds for one call of func(*args)."""
    timer = Timer(lambda: func(*args))
    number,_ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best/number * 1_000_000

def benchmark() -> None:
    for n in sizes:
        for case_name, (a, b, expected) in make_cases(n).items():
            for func in functions:
                assert func(a, b) == expected, f"{func.__name__} wrong on {case_name}"
            print(f"\nn = {n} {case_name}")
            for func in functions:
                print(f"  {func.__name__:<25} {time_per_call(func, a, b):>12.2f} µs per call")

if __name__ == "__main__":
    import doctest
    doctest.testmod()

    benchmark()