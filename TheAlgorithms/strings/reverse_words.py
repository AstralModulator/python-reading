def reverse_words_order(s: str) -> str:
    """
    Reverses the order of words. Ignores Extra whitespace.
    :param s: Input string
    :return: Returns the reversed string

    >>> reverse_words_order("I Love Python")
    'Python Love I'
    >>> reverse_words_order("I Love You")
    'You Love I'
    """

    return " ".join(s.split()[::-1])

if __name__ == "__main__":
    import doctest
    doctest.testmod()