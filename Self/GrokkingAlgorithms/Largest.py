

def find_largest_number(arr: list[int]) -> int:
    """Finds the largest number in a list"""

    if not arr:
        raise ValueError('Cannot find maximum in an empty list')
    if len(arr) == 1:
        return arr[0]
    
    sub_max = find_largest_number(arr[1:])
    return arr[0] if arr[0] > sub_max else sub_max

if __name__ == '__main__':
    import random
    numbers = random.sample(range(20), 20)
    print(numbers)
    print(find_largest_number(numbers))


