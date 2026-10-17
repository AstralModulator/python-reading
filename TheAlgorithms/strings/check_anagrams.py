from collections import defaultdict

def check_anagrams(first_string: str, second_string: str) -> bool:
    """
    Checks if the two input strings are anagrams.(Ignoring Case)
    :param first_string:firs input string
    :param second_string:second input string
    :return:true if the two input strings are anagrams

    >>> check_anagrams("Silent", "Listen")
    True

    >>> check_anagrams('Is this a string?', 'This is a String?')
    True

    >>> check_anagrams('There', 'Their')
    False
    """

    first_string = first_string.strip().lower().replace(' ','')
    second_string = second_string.strip().lower().replace(' ','')

    if len(first_string) != len(second_string):
        return False

    count: defaultdict[str, int] = defaultdict(int)

    for i in range(len(first_string)):
        count[first_string[i]] += 1
        count[second_string[i]] -= 1

    return all(_count == 0 for _count in count.values())

if __name__ == '__main__':
    first_string = input("Input the first string: ")
    second_string = input("Input the second string: ")
    status = check_anagrams(first_string, second_string)
    print(f"{first_string} and {second_string} are {'' if status else 'not '}anagrams")
