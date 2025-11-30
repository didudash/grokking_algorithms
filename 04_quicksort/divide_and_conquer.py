from typing import List
from utils import random_list
import random


def gcd_euclidean_recursive(a: int, b: int) -> int:
    """
    Time complexity: O(log(min(a, b))) TODO: Check
    """
    # Base case
    if b == 0:
        return a
    # Recursive case
    return gcd_euclidean_recursive(a=b, b=a % b)


def sum(input_list: List[int]) -> int:
    total = 0
    for i in input_list:
        total += i
    return total


def sum_recursive(input_list: List[int]) -> int:
    # Base case
    if not input_list:
        return 0
    # Recursive case
    else:
        total = input_list[0] + sum_recursive(input_list=input_list[1:])
    return total


def num_items_recursive(input_list: List) -> int:
    # Base case
    if not input_list:
        return 0
    # Recursive case
    else:
        num_items = 1 + num_items_recursive(input_list=input_list[1:])
    return num_items


def max_number_recursive(input_list: List[int]) -> int:
    # Base case
    if len(input_list) == 1:
        return input_list[0]
    # Recursive case
    else:
        if input_list[0] > max_number_recursive(input_list=input_list[1:]):
            return input_list[0]
        else:
            return max_number_recursive(input_list=input_list[1:])


def quicksort(input_list: List[int]) -> List[int]:
    # Base case
    # If list empthy or with just on element
    if len(input_list) < 2:
        return input_list
    # Recursive case
    else:
        pivot = input_list[0]  # Choosing this pivot could be optimized
        less = [i for i in input_list[1:] if i <= pivot]
        greater = [i for i in input_list[1:] if i > pivot]
        return quicksort(less) + [pivot] + quicksort(greater)


def quicksort_random_pivot(input_list: List[int]) -> List[int]:
    # Base case
    if len(input_list) < 2:
        return input_list
    # Recursive case
    else:
        # Choose random pivot index
        pivot_index = random.randint(0, len(input_list) - 1)
        pivot = input_list[pivot_index]

        # Create list without the pivot element
        remaining = input_list[:pivot_index] + input_list[pivot_index + 1 :]

        less = [i for i in remaining if i <= pivot]
        greater = [i for i in remaining if i > pivot]
        return (
            quicksort_random_pivot(less)
            + [pivot]
            + quicksort_random_pivot(greater)
        )


gcd = gcd_euclidean_recursive(1680, 640)
print(f"GCD is {gcd}")
input_list = random_list(10, 3)
print(f"Input list {input_list}")
total_sum = sum(input_list)
print(f"The total sum is {total_sum}")
total_sum_recursive = sum_recursive(input_list)
print(f"The total sum recursive is {total_sum_recursive}")
num_items_in_list = num_items_recursive(input_list)
print(f"The number of items in the input list is {num_items_in_list}")
max_number = max_number_recursive(input_list)
print(f"The maximum number on the list is {max_number}")
sorted_list = quicksort(input_list)
print(f"The sorted list with quicksort is now {sorted_list}")
