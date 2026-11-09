def find_smallest_index(arr: list) -> int:
    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i

    return smallest_index

def selection_sort(arr: list) -> list:
    copied_arr = arr.copy()
    new_arr = []
    for i in range(len(copied_arr)):
        smallest_index = find_smallest_index(copied_arr)
        new_arr.append(copied_arr.pop(smallest_index))
    return new_arr


if __name__ == '__main__':
    arr = [5, 4, 3, 2, 1]
    print(selection_sort(arr))

