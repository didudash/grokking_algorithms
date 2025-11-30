from typing import List
from utils import random_list


def find_smallest_value_index(input_list: List) -> int:
    smallest = input_list[0]
    smallest_index = 0

    for i in range(1, len(input_list)):
        if input_list[i] < smallest:
            smallest = input_list[i]
            smallest_index = i
    return smallest_index


def selection_sort(input_list: List) -> List:
    sorted_list = []
    for i in range(len(input_list)):
        smallest_index = find_smallest_value_index(input_list)
        sorted_list.append(input_list.pop(smallest_index))
    return sorted_list


my_list = random_list(upper_level=500, number_of_items=100)
sorted_list = selection_sort(input_list=my_list)
print(sorted_list)
