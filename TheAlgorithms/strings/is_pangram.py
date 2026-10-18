from timeit import timeit

pangram_dataset = {
    # Valid Pangrams
    "The quick brown fox jumps over the lazy dog": True,
    "Pack my box with five dozen liquor jugs.": True,
    "Waltz, bad nymph, for quick jigs vex.": True,
    "Sphinx of black quartz, judge my vow.": True,
    "How quickly daft jumping zebras vex!": True,
    "Cwm fjord bank glyphs vext quiz.": True,
    "Mr. Jock, TV quiz PhD, bags few lynx.": True,
    "Blowzy night-frumps vex'd Jack Q.": True,
    "123! THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 456???": True,
    "Glib jocks quiz nymph to vex dwarf.": True,
    "Two driven jocks help fax my big quiz.": True,
    "Bright vixens jump; dozy fowl quack.": True,

    # Non-Pangrams (Near-Misses & Edge Cases)
    "The quick brown fox jumps over the lay dog": False,  # Missing 'z'
    "A quick brown fox jumps over a lazy dog": False,    # Missing 't' (both 'The' and 'the' removed)
    "Pack my bo with five dozen liquor jugs": False,     # Missing 'x'
    "abcdefghijklmnopqrstuvwxy": False,                 # Missing 'z'
    "bcdefghijklmnopqrstuvwxyz": False,                 # Missing 'a'
    "Hello World!": False,
    "": False,
    "1234567890 !@#$%^&*()_+~`-=[]{}|;':\",./<>?": False,
    "Just a normal everyday sentence with no special letter coverage.": False,
}

def is_pangram(input_string: str) -> bool:
    """
    Pangram is a sentence or a phrase that uses the entire alphabet at least once.
    :param input_string: Input string to check
    :return: Return True if input string is a pangram, False otherwise

    >>> is_pangram("The quick brown fox jumps over the lazy dog")
    True
    >>> is_pangram("Waltz, bad nymph, for quick jigs vex.")
    True
    >>> is_pangram("Jived fox nymph grabs quick waltz.")
    True
    >>> is_pangram("My name is Unknown")
    False
    >>> is_pangram("The quick brown fox jumps over the la_y dog")
    False
    """

    input_string = input_string.lower().replace(" ", '')
    frequency = set()
    for char in input_string:
        if "a" <= char <= "z":
            frequency.add(char)

    return len(frequency) == 26

def is_pangram_faster(input_string: str) -> bool:
    """
    Pangram is a sentence or a phrase that uses the entire alphabet at least once.
    :param input_string: Input string to check
    :return: Return True if input string is a pangram, False otherwise

    >>> is_pangram_faster("The quick brown fox jumps over the lazy dog")
    True
    >>> is_pangram_faster("Waltz, bad nymph, for quick jigs vex.")
    True
    >>> is_pangram_faster("Jived fox nymph grabs quick waltz.")
    True
    >>> is_pangram_faster("My name is Unknown")
    False
    >>> is_pangram_faster("The quick brown fox jumps over the la_y dog")
    False
    """

    flag = [False] * 26
    for char in input_string:
        if char.islower():
            flag[ord(char) - 97] = True
        elif char.isupper():
            flag[ord(char) - 65] = True
    return all(flag)

def is_pangram_fastest(input_string: str) -> bool:
    """
    Pangram is a sentence or a phrase that uses the entire alphabet at least once.
    :param input_string: Input string to check
    :return: Return True if input string is a pangram, False otherwise

    >>> is_pangram_fastest("The quick brown fox jumps over the lazy dog")
    True
    >>> is_pangram_fastest("Waltz, bad nymph, for quick jigs vex.")
    True
    >>> is_pangram_fastest("Jived fox nymph grabs quick waltz.")
    True
    >>> is_pangram_fastest("My name is Unknown")
    False
    >>> is_pangram_fastest("The quick brown fox jumps over the la_y dog")
    False
    """

    return len({char for char in input_string.lower() if char.isalpha()}) == 26

def benchmark_function(name:str) -> None:
    stmt = f"all({name}(key) for key, value in pangram_dataset.items())"
    setup = f"from __main__ import pangram_dataset, {name}"
    number = 50000
    result = timeit(stmt = stmt, setup = setup, number = number)
    print(f"{name:<30} ran {number:,} times in {result:.5f} seconds")


if __name__ == "__main__":
    for key, value in pangram_dataset.items():
        assert is_pangram_fastest(key) == value, f"pangram failed on {key}"
        assert is_pangram(key) == value, f"pangram failed on {key}"
        assert is_pangram_faster(key) == value, f"pangram failed on {key}"

    benchmark_function("is_pangram")
    benchmark_function("is_pangram_faster")
    benchmark_function("is_pangram_fastest")