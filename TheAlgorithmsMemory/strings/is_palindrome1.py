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

# Ensuring our test_data is valid
assert all((key == key[::-1]) == value for key, value in test_data.items())


def is_palindrome(s: str) -> bool:
    """
    Checks if the string is a palindrome using two pointers
    :param s: Input string
    :return: Return True if string is a palindrome False otherwise

    >>> all(is_palindrome(key) == value for key, value in test_data.items())
    True
    """

    start_i = 0
    end_i = len(s) - 1
    while start_i < end_i:
        if s[start_i] == s[end_i]:
            start_i += 1
            end_i -= 1
        else:
            return False

    return True


def is_palindrome_traversal(s: str) -> bool:
    """
    Checks if the string is a palindrome by comparing the first half
    of the string against the mirrored second half
    :param s: Input string
    :return: Return True if string is a palindrome False otherwise

    >>> all(is_palindrome_traversal(key) == value for key, value in test_data.items())
    True
    """

    n = len(s)
    end = n // 2

    return all(s[i] == s[n - i - 1] for i in range(end))


def is_palindrome_recursive(s: str) -> bool:
    """
    Checks if the string is a palindrome using recursion
    :param s: Input string
    :return: Return True if string is a palindrome False otherwise

    >>> all(is_palindrome_recursive(key) == value for key, value in test_data.items())
    True
    """

    if len(s) <= 1:
        return True
    if s[0] == s[-1]:
        return is_palindrome_recursive(s[1:-1])
    return False


def is_palindrome_slice(s: str) -> bool:
    """
    Checks if the string is a palindrome by comparing it to its reverse
    :param s: Input string
    :return: Return True if string is a palindrome False otherwise

    >>> all(is_palindrome_slice(key) == value for key, value in test_data.items())
    True
    """

    return s == s[::-1]


test_data_ignore_case_and_spaces = {
    "A man a plan a canal Panama": True,
    "Was it a car or a cat I saw?": True,
    "Hello World": False,
    "Never Odd or Even": True,
    "": True,
}


def is_palindrome_ignore_case_and_spaces(s: str) -> bool:
    """
    Checks if the string is a palindrome, ignoring case, spaces and punctuation
    :param s: Input string
    :return: Return True if string is a palindrome False otherwise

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


def benchmark_function(name: str) -> None:
    stmt = f"all({name}(key) == value for key, value in test_data.items())"
    setup = f"from __main__ import test_data, {name}"
    number = 50000
    result = timeit(stmt=stmt, setup=setup, number=number)
    print(f"{name:<30} ran {number:,} times in {result:.5f} seconds")


if __name__ == "__main__":
    for key, value in test_data.items():
        assert is_palindrome(key) == is_palindrome_slice(key)
        assert is_palindrome(key) == is_palindrome_recursive(key)
        assert is_palindrome(key) == is_palindrome_traversal(key)
        print(f"{key:21} {value}")

    for key, value in test_data_ignore_case_and_spaces.items():
        assert is_palindrome_ignore_case_and_spaces(key) == value

    benchmark_function("is_palindrome")
    benchmark_function("is_palindrome_traversal")
    benchmark_function("is_palindrome_recursive")
    benchmark_function("is_palindrome_slice")
    benchmark_function("is_palindrome_ignore_case_and_spaces")
