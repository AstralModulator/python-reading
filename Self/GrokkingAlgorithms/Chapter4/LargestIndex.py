import random

def find_largest_recurrsive(arr: list[int], largest_index = 0, index = 0) -> int:
    """Find the value of the largest element"""
    if not arr:
        raise ValueError('Cannot Find Maximum in an Empty List.')

    if index == len(arr) - 1:
       return arr[largest_index] if arr[largest_index] > arr[index] else arr[index]
    return find_largest_recurrsive(arr, index, index + 1) if arr[index] > arr[largest_index] else find_largest_recurrsive(arr, largest_index, index + 1)


if __name__ == '__main__':
    numbers = random.sample(range(10), 10)
    print(numbers)
    print(find_largest_recurrsive(numbers))





