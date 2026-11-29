"""
    Naive string search refers to a brute force pattern search inside a string.
    The needle/pattern is slid on the haystack. If the starting of the haystack 
    matches the starting of the needle the whole pattern ic checked if present.
"""

def naive_string_search(haystack: str, needle: str) -> int:
    """Performs a naive string search"""
    n, m = len(haystack), len(needle)
    matches = []
    for i in range(n - m + 1):
        j = 0
        while j < m and haystack[i+j] == needle[j]:
            j += 1
        if j == m:
            matches.append(i)
    return matches

if __name__ == '__main__':
    assert naive_string_search("ABCDEFG", "DE") == [3]
    print(naive_string_search("ABAAABCDBBABCDDEBCABC", "ABC"))
