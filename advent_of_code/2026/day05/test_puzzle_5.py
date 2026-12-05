import pytest

from .puzzle_5 import *


@pytest.mark.parametrize(
    ["operation", "base_value", "expected_value"],
    [
        ("[3]", 0, 3),
        ("[3]", 3, 33),
        ("[*11]", 0, 0),
        ("[*11]", 123, 1353),
        ("[/7]", 118, 16),
        ("[/7]", 16, 2),
        ("[1->8]", 101, 808),
        ("[0->8]", 0, 8),
        ("[oct]", 123, 173),
        ("[oct]", 173, 255),
        ("[bksp]", 26, 2),
        ("[bksp]", 2, 0),
        ("[bksp]", 0, 0),
    ],
)
def test_apply_operation(
    operation: str,
    base_value: int,
    expected_value: int,
) -> None:
    assert apply_operation(operation, base_value) == expected_value


def test_part_a():
    operations: list[str] = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
    reachable_numbers = find_reachable_numbers_in_n_steps(operations, {0}, n=3)

    assert sum(reachable_numbers) == 4268


def test_part_b():
    operations: list[str] = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
    reachable_numbers = find_all_reachable_numbers(operations, {0})

    assert sum(reachable_numbers) == 35332647
