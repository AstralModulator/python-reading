"""Anagram checkers, a randomized self-test, and a benchmark.

Run:  python check_anagrams1.py
"""
import random
import string
import timeit
from collections import Counter
from typing import Callable

Checker = Callable[[str, str], bool]

# anagram_hybrid tunables (see its docstring)
SAMPLE = 256  # how many leading chars to scan when guessing the alphabet
WIDE_ALPHABET = 100  # more distinct chars than this in the sample -> use Counter

LOWER = frozenset(string.ascii_lowercase)


# 1. Sorting: O(n log n) time | O(n) space
def anagram_sort(s1: str, s2: str) -> bool:
    return len(s1) == len(s2) and sorted(s1) == sorted(s2)


# 2. collections.Counter: O(n) time | O(k) space, works for any Unicode
def anagram_counter(s1: str, s2: str) -> bool:
    return len(s1) == len(s2) and Counter(s1) == Counter(s2)


# 3. Fixed frequency array (lowercase a-z ONLY): O(n) time | O(1) space
def anagram_freq_array(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    counts = [0] * 26
    for c1, c2 in zip(s1, s2):
        counts[ord(c1) - 97] += 1
        counts[ord(c2) - 97] -= 1
    return not any(counts)


# 4. set + str.count: O(n * k) time | O(k) space. C-speed scans, great for small k.
def anagram_str_count(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    for ch in set(s1):
        if s1.count(ch) != s2.count(ch):
            return False
    return True


# 5. Hybrid: str.count scans without ever building a full-length set.
def anagram_hybrid(
    s1: str, s2: str, sample: int = SAMPLE, wide: int = WIDE_ALPHABET
) -> bool:
    """
    Guess the alphabet from a short prefix instead of set()-ing all of s1
    (that O(n) Python-level pass costs more than the C-speed counting itself).

    * Prefix has > `wide` distinct chars -> k is large, so one Counter pass beats
      k separate scans.
    * Otherwise count each guessed char in both strings. If every count matches
      AND they add up to len(s1), the guessed alphabet covers *both* strings
      completely, so no second set(s2) is needed.
    * If the total falls short, the prefix missed rare chars: finish with the
      exact full-alphabet check.
    """
    n = len(s1)
    if n != len(s2):
        return False
    chars = set(s1[:sample])
    if len(chars) > wide:
        return Counter(s1) == Counter(s2)
    seen = 0
    for ch in chars:
        c = s1.count(ch)
        if c != s2.count(ch):
            return False
        seen += c
    return seen == n or anagram_str_count(s1, s2)


# (label, function, supports only lowercase a-z)
SOLUTIONS: list[tuple[str, Checker, bool]] = [
    ("sorted()", anagram_sort, False),
    ("Counter()", anagram_counter, False),
    ("freq_array[26]", anagram_freq_array, True),
    ("set + str.count", anagram_str_count, False),
    ("hybrid", anagram_hybrid, False),
]


def is_lower_ascii(*strings: str) -> bool:
    return all(set(s) <= LOWER for s in strings)


def self_test(rounds: int = 4000) -> None:
    """Fuzz every implementation against the sorted() reference."""
    rng = random.Random(1)
    alphabets = ["ab", string.ascii_lowercase, "日本語àéü😀"]
    for _ in range(rounds):
        alpha = rng.choice(alphabets)
        a = "".join(rng.choices(alpha, k=rng.randint(0, 30)))
        b = list(a)
        rng.shuffle(b)
        if b and rng.random() < 0.5:  # sometimes perturb one char
            b[rng.randrange(len(b))] = rng.choice(alpha)
        b = "".join(b)
        expected = sorted(a) == sorted(b)
        for name, fn, lower_only in SOLUTIONS:
            if lower_only and not is_lower_ascii(a, b):
                continue
            assert fn(a, b) == expected, f"{name} wrong on {a!r} vs {b!r}"
        # Force hybrid's rarely-hit branches:
        #   tiny sample -> prefix misses chars -> fallback to the exact check
        #   wide=2      -> Counter path
        assert anagram_hybrid(a, b, sample=3) == expected, f"sample=3 on {a!r} vs {b!r}"
        assert anagram_hybrid(a, b, sample=1) == expected, f"sample=1 on {a!r} vs {b!r}"
        assert anagram_hybrid(a, b, wide=2) == expected, f"wide=2 on {a!r} vs {b!r}"


def make_test_cases() -> dict[str, tuple[str, str, bool]]:
    """name -> (s1, s2, lowercase_only)"""
    rng = random.Random(42)

    def rand_str(n: int, alphabet: str) -> str:
        return "".join(rng.choices(alphabet, k=n))

    def shuffled(s: str) -> str:
        arr = list(s)
        rng.shuffle(arr)
        return "".join(arr)

    short = rand_str(50, string.ascii_lowercase)
    long_ = rand_str(50_000, string.ascii_lowercase)
    last_char_differs = long_[:-1] + ("a" if long_[-1] != "a" else "b")

    small_alpha = rand_str(50_000, string.ascii_lowercase[:13])  # no 'z' in it
    alien_char = small_alpha[:-1] + "z"  # one char outside the alphabet

    wide_alpha = "".join(chr(0x4E00 + i) for i in range(1000))
    wide = rand_str(20_000, wide_alpha)

    return {
        "Short anagram (n=50)": (short, shuffled(short), True),
        "Long anagram (n=50k)": (long_, shuffled(long_), True),
        "Long, differs only in last char (n=50k)": (long_, last_char_differs, True),
        "Long, alien char (n=50k, 13-letter alphabet)": (small_alpha, alien_char, True),
        "Wide alphabet anagram (n=20k, 1000 symbols)": (wide, shuffled(wide), False),
    }


def best_time_us(fn: Checker, s1: str, s2: str) -> float:
    """Best-of-3 mean time per call, in microseconds."""
    timer = timeit.Timer(lambda: fn(s1, s2))
    number, _ = timer.autorange()
    return min(timer.repeat(repeat=3, number=number)) / number * 1e6


def benchmark() -> None:
    for case_name, (s1, s2, lower_only) in make_test_cases().items():
        print(f"\n=== {case_name} ===")
        results = [
            (best_time_us(fn, s1, s2), name)
            for name, fn, needs_lower in SOLUTIONS
            if lower_only or not needs_lower
        ]
        results.sort()
        fastest = results[0][0]
        for us, name in results:
            print(f"  {name:<16}{us:12.2f} us  ({us / fastest:.2f}x)")


if __name__ == "__main__":
    self_test()
    print("self-test passed")
    benchmark()
