def reverse_words(input: str) -> bool:
    """
    Reverses the order of words in a sentence.
    Removes extra whitespace.
    :param input: Sentence
    :return: Oreder reversed sentence

    >>> reverse_words("Hello World")
    'World Hello'

    >>> reverse_words('      Is      this       a       palindrome?')
    'palindrome? a this Is'

    >>> reverse_words('I Love You')
    'You Love I'
    """

    input = input.split()
    return " ".join(word for word in input[::-1])

if __name__ == "__main__":
    import doctest
    doctest.testmod()
