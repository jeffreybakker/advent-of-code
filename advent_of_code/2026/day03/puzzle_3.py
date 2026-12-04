from pathlib import Path
from typing import Iterator, Iterable

from tqdm import tqdm

type GridType = list[list[str]]


def parse_grid(grid_str: str) -> GridType:
    grid_str = grid_str.strip()
    return [list(line) for line in grid_str.split("\n")]


def grid_size(grid: GridType) -> int:
    height = len(grid)
    width = len(grid[0]) if height > 0 else 0
    return width * height


def walk_grid(grid: GridType, *, start_y: int = 0, start_x: int = 0) -> Iterator[tuple[int, int, str]]:
    for y_idx, row in enumerate(grid[start_y:], start=start_y):
        for x_idx, cell in enumerate(row[start_x:], start=start_x):
            yield y_idx, x_idx, cell


def is_square(grid: GridType, *, start_y: int, start_x: int, offset: tuple[int, int]) -> bool:
    offset_y, offset_x = offset
    for yy, yx, xx, xy in (
        (0, 0, 0, 0),  # top-left
        (1, 0, 1, 0),  # top-right
        (1, 1, 1, -1),  # bottom-right
        (0, 1, 0, -1),  # bottom-left
    ):
        y = start_y + yy * offset_y + yx * offset_x
        if y < 0 or y >= len(grid):
            return False

        x = start_x + xy * offset_y + xx * offset_x
        if x < 0 or x >= len(grid[0]):
            return False

        cell = grid[y][x]
        if cell != "#":
            return False

    return True


def find_square_candidates(grid: GridType, *, y_idx: int, x_idx: int) -> Iterable[tuple[int, int]]:
    # Looking for #s with (at most) 90deg offset towards bottom right
    for other_y, other_x, cell in walk_grid(grid, start_y=y_idx, start_x=x_idx+1):
        # Don't care if it is not a "#"
        if cell != "#":
            continue

        offset_y = other_y - y_idx
        offset_x = other_x - x_idx
        yield offset_y, offset_x


def count_squares(grid: GridType, *, rotated: bool = False) -> int:
    total = 0
    for y_idx, x_idx, cell in tqdm(walk_grid(grid), total=grid_size(grid)):
        # We only start checking if we've found a "#"
        if cell != "#":
            continue

        # Look and test candidates for squares
        for offset in find_square_candidates(grid, y_idx=y_idx, x_idx=x_idx):
            # Skip all vertical search if rotated flag is False
            offset_y, _ = offset
            if not rotated and offset_y > 0:
                # We can break since grid walking happens on x-axis first, then y-axis
                break

            total += is_square(grid, start_y=y_idx, start_x=x_idx, offset=offset)

    return total


##
# Part A
##
with open(Path(__file__).parent / "input_a.txt", "r") as f:
    _grid = parse_grid(f.read())
    print("Part A:", count_squares(_grid))


##
# Part B
##
print("Part B:", count_squares(_grid, rotated=True))
