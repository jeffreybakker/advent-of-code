import functools
from collections import defaultdict

from tqdm import tqdm

WAYPOINT_PATTERN = "roygbv"

with open("input_a.txt") as f:
    program = f.read().strip()


# Uncomment for tests
# program = "roygbv"
# program = "vbgyor"
# program = "vvvvvv"

# program = "vrvbvg"
# program = "groovyyoyo"
# program = "roygbvroygbvroygbv"


##
# Part A
##


@functools.cache
def get_dist(current_position: str, target_position: str) -> int:
    current_index = WAYPOINT_PATTERN.find(current_position)
    target_index = WAYPOINT_PATTERN.find(target_position)

    length = (target_index - current_index) % len(WAYPOINT_PATTERN)
    if length == 0:
        length += len(WAYPOINT_PATTERN)

    return length


def get_program_length(p: str, start_position: str) -> int:
    total_length = 0
    position = start_position

    for char in tqdm(p):
        total_length += get_dist(position, char)
        position = char

    return total_length


print("Part A:", get_program_length(program, "r"))


##
# Part B
##
def get_inventory(p: str) -> dict[str, int]:
    letters: dict[str, int] = defaultdict(int)
    for char in p:
        letters[char] += 1

    return dict(letters)


def rearrange(p: str, start_position: str) -> str:
    inventory = get_inventory(p)
    new_program = ""

    position = start_position
    while True:
        # Append all letters to the program
        new_program += position * inventory[position]
        inventory.pop(position)

        # Then determine the next letter
        if len(inventory) == 0:
            break

        position = max(
            inventory.keys(),
            key=lambda next: get_dist(position, next)
        )

    return new_program


rearranged_program = rearrange(program, "r")
print(rearranged_program)
rearranged_length = get_program_length(rearranged_program, "r")
print("Part B:", rearranged_length)
