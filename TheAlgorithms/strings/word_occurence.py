from collections import defaultdict, Counter

def word_occurence(sentence: str) -> int:
    """Counts the word occurence in a sentence"""

    counter: defaultdict[str, int] = defaultdict(int)
    for word in sentence.split():
        counter[word] += 1
    print(counter)

def word_occurence_counter(sentence: str) -> int:
    """Counts the word occurence in a sentence with Counter"""

    counter = Counter(sentence.split())
    print(counter)


