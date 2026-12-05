import functools
from itertools import count
from pathlib import Path

from tqdm import trange, tqdm


@functools.cache
def apply_operation(operation: str, base_value: int) -> int:
    operation = operation.strip().strip("[]")

    if operation.startswith("*"):
        op_value = int(operation[1:])
        return base_value * op_value
    elif operation.startswith("/"):
        op_value = int(operation[1:])
        return base_value // op_value  # integer division
    elif operation == "oct":
        return int(oct(base_value)[2:])
    elif operation == "bksp":
        new_value = str(base_value)[:-1]
        if new_value == "":
            return 0
        return int(new_value)
    elif "->" in operation:
        old, new = operation.split("->", maxsplit=1)
        return int(str(base_value).replace(old, new))
    elif operation.isnumeric():
        return int(str(base_value) + operation)

    raise ValueError(f"Unknown operation: [{operation}]")


def find_reachable_numbers(operations: list[str], base_values: set[int]) -> set[int]:
    new_reachable_numbers = set()

    for base_value in base_values:
        for operation in operations:
            new_value = apply_operation(operation, base_value)
            if new_value in base_values:
                continue

            # The display can only hold 4 numbers...
            if new_value > 9999:
                continue

            new_reachable_numbers.add(new_value)

    return new_reachable_numbers


def find_reachable_numbers_in_n_steps(operations: list[str], base_values: set[int], *, n: int) -> set[int]:
    all_numbers = set(base_values)
    next_base_values = set(base_values)
    for _ in trange(n):
        found_numbers = find_reachable_numbers(operations, next_base_values)
        new_numbers = found_numbers.difference(all_numbers)

        all_numbers = all_numbers.union(new_numbers)
        next_base_values = new_numbers

    return all_numbers


##
# Part A
##
with open(Path(__file__).parent / "input_a.txt", "r") as f:
    _operations: list[str] = f.read().strip().split(" ")

print("Part A:", sum(find_reachable_numbers_in_n_steps(_operations, {0}, n=3)))


##
# Part B
##
def find_all_reachable_numbers(operations: list[str], base_values: set[int]) -> set[int]:
    all_numbers = set(base_values)
    next_base_values = set(base_values)
    for _ in tqdm(count()):
        found_numbers = find_reachable_numbers(operations, next_base_values)
        new_numbers = found_numbers.difference(all_numbers)
        if len(new_numbers) == 0:
            break

        all_numbers = all_numbers.union(new_numbers)
        next_base_values = new_numbers

    return all_numbers



print("Part B:", sum(find_all_reachable_numbers(_operations, {0})))
