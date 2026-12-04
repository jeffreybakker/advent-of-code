from typing import Mapping

import pytest

from .puzzle_3 import parse_grid, count_squares

test_grids: Mapping[str, int] = {
    # 1 square
    """
#...#
.....
.....
.....
#...#
    """: 1,
    """
.#..#
.....
.....
.#..#
.....
    """: 1,
    """
.....
.....
.##..
.##..
.....
    """: 1,
    """
#.###
.##.#
##.##
.#.#.
.##.#
    """: 1,

    # 2 squares
    """
#..#
.##.
.##.
#..#
    """: 2,
    """
#...#
.....
..#.#
.....
#.#.#
    """: 2,
    """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
    """: 2,
    """
.##..
.##.#
.....
#.##.
..##.
    """: 2,

    # 5 squares
    """
#.#.#
.....
#.#.#
.....
#.#.#
    """: 5,

    # 30 squares
    """
#####
#####
#####
#####
#####
    """: 30,
}


@pytest.mark.parametrize(
    ["grid_str", "expected_count"],
    [(grid_str, expected_count) for grid_str, expected_count in test_grids.items()]
)
def test_count_squares(grid_str: str, expected_count: int) -> None:
    grid = parse_grid(grid_str)
    found_squares = count_squares(grid)
    assert found_squares == expected_count


test_grids_rotated = {
    # 1 square
    """
#...#
.....
.....
.....
#...#
    """: 1,
    """
.#...
....#
.....
#....
...#.
    """: 1,
    """
..#..
.....
#...#
.....
..#..
    """: 1,
    """
....#..
.......
#......
.......
......#
.......
..#....
    """: 1,

    # 6 squares
    """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
    """: 6,
    """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
    """: 6,

    # 5 squares
    """
#.###
.##.#
##.##
.#.#.
.##.#
    """: 5,

    # 196 squares
    """
#######
#######
#######
#######
#######
#######
#######
    """: 196,
}


@pytest.mark.parametrize(
    ["grid_str", "expected_count"],
    [(grid_str, expected_count) for grid_str, expected_count in test_grids_rotated.items()]
)
def test_count_squares_rotated(grid_str: str, expected_count: int) -> None:
    grid = parse_grid(grid_str)
    found_squares = count_squares(grid, rotated=True)
    assert found_squares == expected_count
