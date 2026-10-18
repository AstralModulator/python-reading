from timeit import Timer
import string

def is_pangram(input_string: str) -> bool:
    """
    Pangrams are phrase that uses every letter in the alphabet at least once.
    :param input_string: Input string
    :return: Returns True if input_string is a pangram, False otherwise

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

    frequency = set()
    for char in input_string.lower():
        if char.isalpha():
            frequency.add(char)

    return len(frequency) == 26


def is_pangram_faster(input_string: str) -> bool:
    """
    Pangrams are phrase that uses every letter in the alphabet at least once.
    :param input_string: Input string
    :return: Returns True if input_string is a pangram, False otherwise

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

    flags = [False] * 26
    for char in input_string.lower():
        if char.isalpha():
            flags[ord(char) - 97] = True

    return all(flags)

def is_pangram_fastest(input_string: str) -> bool:
    """
    Pangrams are phrase that uses every letter in the alphabet at least once.
    :param input_string: Input string
    :return: Returns True if input_string is a pangram, False otherwise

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

functions = [is_pangram, is_pangram_faster, is_pangram_fastest]

def timer_per_call(func, st: str, repeat: int = 5) -> float:
    timer = Timer(lambda: func(st))
    number,_ = timer.autorange()
    best = min(timer.repeat(repeat = repeat, number = number))
    return best/number * 1_000_000

def benchmark():
    for key, value in pangram_dataset.items():
        for func in functions:
            assert func(key) == value, f"{func} failed at phrase {key}"

        for func in functions:
            print(f"{func.__name__:<25} {timer_per_call(func, key):>12.2f} micro sec per call.")

if __name__ == "__main__":
    import doctest
    doctest.testmod()
    benchmark()