def remove_duplicates(sentence: str) -> str:
    """Removes duplicate words from the input sentence"""
    return " ".join(set(sentence.split()))

if __name__ == '__main__':
    sentence = str(input('Enter a sentence'))
    print(f"After removing duplicates: {remove_duplicates(sentence)}")
