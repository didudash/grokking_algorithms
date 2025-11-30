from typing import List
import random


def random_list(upper_level: int, number_of_items: int) -> List[int]:
    return [random.randint(1, upper_level) for _ in range(number_of_items)]
