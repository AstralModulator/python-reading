from timeit import Timer
from collections import defaultdict

def check_anagrams(first_input: str, second_input: str) -> bool:
    """Checks if the input strings are anagrams"""
    
    first_input = first_input.lower().replace(' ','')
    second_input = second_input.lower().replace(' ','')
    count : defaultdict[str: int] = defaultdict(int)
    for a, b in zip(first_input, second_input):
        count[a] += 1
        count[b] -= 1

    return all([_count == 0 for _count in count.values()])

if __name__ == '__main__':
    print(check_anagrams('Silent', 'Listen'))


