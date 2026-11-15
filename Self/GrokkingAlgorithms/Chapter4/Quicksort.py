def quicksort(arr: list[int]) -> list:
    """Sorts the list using Quicksort Algorithm"""
    if len(arr) <= 1:
        return arr 
    if len(arr) == 2:
        return arr if arr[0] < arr[1] else list(reversed(arr))
    smaller = [x for x in arr[1:] if x <= arr[0]]
    larger = [x for x in arr if x > arr[0]]
    return quicksort(smaller) + arr[:1] + quicksort(larger)
