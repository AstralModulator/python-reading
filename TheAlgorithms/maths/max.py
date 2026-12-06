"""
Finds the maximum number in a list.
"""

import random


def find_max_iterative(nums: list[int | float]) -> int | float:
    """
    Finds the maximum number in a list via iteration.
    """
    if len(nums) == 1:
        return nums[0]
    largest = 0
    for val in nums:
        largest = max(largest, val)
    return largest


def find_max_recursive(nums: list[int | float]) -> int | float:
    """
    Finds the maximum number in a list via recurrsion.
    """
    largest = nums[random.choice(range(len(nums)))]
    larger = [x for x in nums if x > largest]
    if len(larger) < 2:
        return larger
    return find_max_recursive(larger)


if __name__ == "__main__":
    nums = random.choices(range(100), k=10)
    print(nums)
    print(find_max_recursive(nums))
