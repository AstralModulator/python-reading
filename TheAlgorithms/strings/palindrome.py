from os import MFD_ALLOW_SEALING
from timeit import timeit

test_data = {
    "MALAYALAM": True,
    "String": False,
    "rotor": True,
    "level": True,
    "A": True,
    "BB": True,
    "ABC": False,
    "amanaplanacanalpanama": True,  # "a man a plan a canal panama"
    "abcdba": False,
    "AB": False,
}
#Ensure our test data is valid
assert all((key == key[::-1]) == value for key, value in test_data.items())

def is_pallindrome(s: str) -> bool:
    """
    Return True if s is a palindrome false otherwise

    >>> all(is_pallindrome(key) == value for key, value in test_data.items())
    True
    """

    start_i = 0
    end_i = len(s) - 1
    while end_i > start_i:
        if s[start_i] == s[end_i]:
            start_i += 1
            end_i -= 1
        else:
            return False
    return True



def is_pallindrome_traversal(s: str) -> bool:
    """
    return True if s is a pallindrome False otherwise.

    >>> all(is_pallindrome_traversal(key) == value for key, value in test_data.items())
    True
    """

    n = len(s)
    end = n // 2

    return all(s[i] == s[n-i-1] for i in range(end))

def is_palindrome_recurrsive(s: str) -> bool:
    """
    return True if s is a palindrome False otherwise.
    :param s: Input string
    :return: True if s is a palindrome False otherwise

    >>> all(is_palindrome_recurrsive(key) == value for key, value in test_data.items())
    True
    """

    if len(s) <= 1:
        return True
    if s[0] == s[len(s) - 1]:
        return is_palindrome_recurrsive(s[1:-1])
    else:
        return False


def is_palindrome_slice(s: str) -> bool:
    """
    return True if s is a palindrome False otherwise.
    :param s: Input string
    :return: True if s is a palindrome False otherwise

    >>> all(is_palindrome_slice(key) == value for key, value in test_data.items())
    True
    """

    return s == s[::-1]

def is_palindrome_ignore_case_and_spaces(s: str) -> bool:
    """
    Return True if s is a palindrome, ignoring case, spaces, and punctuation.
    Otherwise return False.

    >>> is_palindrome_ignore_case_and_spaces("A man a plan a canal Panama")
    True
    >>> is_palindrome_ignore_case_and_spaces("Was it a car or a cat I saw?")
    True
    >>> is_palindrome_ignore_case_and_spaces("Hello World")
    False
    >>> is_palindrome_ignore_case_and_spaces("Never Odd or Even")
    True
    >>> is_palindrome_ignore_case_and_spaces("")
    True
    """

    s = "".join(char.lower() for char in s if char.isalnum())
    return s == s[::-1]

test_data_ignore_case_and_spaces = {
    "A man a plan a canal Panama": True,
    "Was it a car or a cat I saw?": True,
    "Hello World": False,
    "Never Odd or Even": True,
    "": True,
}

def benchmark_function(name: str) -> None:
    stmt = f"all({name}(key) == value for key, value in test_data.items())"
    setup = f"from __main__ import test_data, {name}"
    number = 50000
    result = timeit(stmt=stmt, setup=setup, number=number)
    print(f"{name:<35} finished {number:,} runs in {result:.5f} seconds")

if __name__ == "__main__":
    for key, value in test_data.items():
        assert is_pallindrome(key) == is_palindrome_slice(key)
        assert is_pallindrome(key) == is_palindrome_recurrsive(key)
        print(f"{key:21} {value}")

    for key, value in test_data_ignore_case_and_spaces.items():
        assert is_palindrome_ignore_case_and_spaces(key) == value

    print('a man a plan a canal Panama')

    benchmark_function('is_pallindrome')
    benchmark_function('is_palindrome_slice')
    benchmark_function("is_pallindrome_traversal")
    benchmark_function("is_palindrome_recurrsive")
    benchmark_function("is_palindrome_ignore_case_and_spaces")