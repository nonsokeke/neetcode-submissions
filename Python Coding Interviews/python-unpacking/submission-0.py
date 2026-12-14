from typing import List, Tuple


def sum_3_integers(triplet: List[int]) -> int:
    first_list = triplet
    x, y, z = first_list
    total =  x + y + z
    return total


def compute_volume(box_dimensions: Tuple[int, int, int]) -> int:
    calc = box_dimensions
    x, y, z = calc
    volume = x * y * z
    return volume
  

# do not modify below this line
print(sum_3_integers([1, 2, 3]))
print(sum_3_integers([4, 6, 2]))

print(compute_volume((1, 2, 3)))
print(compute_volume((3, 2, 1)))
print(compute_volume((3, 9, 7)))
