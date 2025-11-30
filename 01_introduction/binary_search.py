from typing import List
from utils import random_list


def binary_search(input_list: List[int], item: int) -> None:
    # sort list
    input_list.sort()
    low = 0
    high = len(input_list) - 1
    tries = 0

    while low <= high:
        mid = (low + high) // 2
        guess = input_list[mid]
        tries += 1

        if guess == item:
            print(f"I have guessed the number in {tries} trie/s")
            return

        if guess > item:
            high = mid - 1
        else:
            low = mid + 1

    print(f"The item is not on the list after {tries} tries")


my_list = random_list(upper_level=500, number_of_items=100)
print(my_list)
binary_search(input_list=my_list, item=0)
