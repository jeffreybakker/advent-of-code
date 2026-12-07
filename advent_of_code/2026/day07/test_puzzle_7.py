import pytest

from .puzzle_7 import (
    UnknownLocationException,
    apply_instruction,
    parse_instructions,
    solve,
)


@pytest.mark.parametrize(
    ["state", "target_node", "instruction", "expected_coords"],
    [
        ({}, "A", "at 10606,13707", (10606, 13707)),
        ({"A": (10606, 13707)}, "B", "+17,-161 from A", (10623, 13546)),
        ({"D": (10501, 13717)}, "C", "-91,+60 from D", (10410, 13777)),
        ({"H": (1, 2)}, "G", "+0,-0 from H", (1, 2)),
        (
            {"E": (10379, 13888), "B": (10623, 13546)},
            "D",
            "between E and B",
            (10501, 13717),
        ),
        (
            {"F": (9960, 13817), "C": (10410, 13777)},
            "SHOVEL",
            "between F and C",
            (10185, 13797),
        ),
        ({}, "E", "at 10379,13888", (10379, 13888)),
        ({}, "F", "at 9960,13817", (9960, 13817)),
    ],
)
def test_apply_instruction(
    state: dict[str, tuple[int, int]],
    target_node: str,
    instruction: str,
    expected_coords: tuple[int, int],
) -> None:
    assert apply_instruction(state, target_node, instruction)[target_node] == expected_coords


@pytest.mark.parametrize(
    ["state", "target_node", "instruction"],
    [
        ({"F": (9960, 13817)}, "SHOVEL", "between F and C"),
        ({}, "C", "-91,+60 from D"),
        ({"E": (10379, 13888)}, "D", "between E and B"),
    ],
)
def test_apply_instruction_with_unknown_location(
    state: dict[str, tuple[int, int]],
    target_node: str,
    instruction: str,
) -> None:
    with pytest.raises(UnknownLocationException):
        apply_instruction(state, target_node, instruction)


def test_solve_example() -> None:
    instructions = parse_instructions(
        """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
    )

    assert solve("SHOVEL", instructions) == {
        "A": (10606, 13707),
        "B": (10623, 13546),
        "C": (10410, 13777),
        "D": (10501, 13717),
        "E": (10379, 13888),
        "F": (9960, 13817),
        "SHOVEL": (10185, 13797),
    }
