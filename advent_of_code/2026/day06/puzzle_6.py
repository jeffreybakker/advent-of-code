import math
from collections import defaultdict
from functools import reduce
from typing import Mapping, Callable

type Coords = tuple[int, int]  # y, x
type EdgeMap = Mapping[int, set[int]]
type Grid = list[list[int]]


def parse_input(raw_text: str) -> EdgeMap:
    result: dict[int, set[int]] = defaultdict(set)

    raw_text = raw_text.strip()
    for line in raw_text.split("\n"):
        line = line.strip()
        if not line:
            continue

        node_from, nodes_to = line.split("-")
        for node_to in nodes_to.split(","):
            result[int(node_from)].add(int(node_to))
            result[int(node_to)].add(int(node_from))

    return dict(result)


def filter_by_num_neighbours(edge_map: EdgeMap, n_neighbours: int) -> EdgeMap:
    result = dict()
    for node, neighbours in edge_map.items():
        if len(neighbours) != n_neighbours:
            continue

        result[node] = neighbours

    return result


def filter_by_known_neighbours(edge_map: EdgeMap, known_neighbours: set[int]) -> EdgeMap:
    # Candidates are the intersection of neighbours of known neighbours...
    candidates = reduce(
        lambda a, b: a & b,
        (edge_map[neighbour] for neighbour in known_neighbours),
    )

    # Construct the filtered edgemap
    result = dict()
    for candidate in candidates:
        result[candidate] = edge_map[candidate]

    return result


def filter_by_filled_grid(edge_map: EdgeMap, grid: Grid) -> EdgeMap:
    filled_nodes = {node for row in grid for node in row if node != 0}
    return {node: neighbours for node, neighbours in edge_map.items() if node not in filled_nodes}


def determine_size(edge_map: EdgeMap) -> int:
    num_nodes = len(list(edge_map.keys()))
    size = int(math.sqrt(num_nodes))
    if size * size != num_nodes:
        raise ValueError(f"Expected a square map, not possible with max-node of {num_nodes}")
    if size % 2 != 1:
        raise ValueError(f"Expected uneven size (to determine center), got {size}")

    return int(size)


def get_neighbours(grid: Grid, *, y: int, x: int) -> set[int]:
    result = set()
    for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        yy = y + dy
        xx = x + dx

        if yy < 0 or yy >= len(grid):
            continue

        row = grid[yy]
        if xx < 0 or xx >= len(row):
            continue

        node = row[xx]
        if node == 0:
            continue

        result.add(row[xx])

    return result


def solve_grid(edge_map: EdgeMap) -> Grid:
    grid_size = determine_size(edge_map)
    grid = [[0 for _ in range(grid_size)] for _ in range(grid_size)]

    # Seed the grid by placing a random corner piece (with num_neighbours=2)
    seed_candidates = filter_by_num_neighbours(edge_map, 2)
    grid[0][0] = next(iter(seed_candidates))

    # After the seed, we need to place one more seed along one of the grid edges to start solving the rest.
    # The corner piece should have 2 neighbours, so just pick one of them. This sets the rotation of the grid
    seed_candidates = filter_by_known_neighbours(edge_map, {grid[0][0]})
    grid[0][1] = next(iter(seed_candidates))

    # Seed the queue
    queue = [(1, 0), (1, 1), (0, 2)]
    while len(queue) > 0:
        y, x = queue.pop(0)

        # Filter by known neighbours
        candidates = filter_by_known_neighbours(edge_map, get_neighbours(grid, y=y, x=x))
        candidates = filter_by_filled_grid(candidates, grid)

        if len(candidates) != 1:
            raise RuntimeError(f"Expected to have 1 candidate for ({y}, {x}), got {len(candidates)}")

        # Update the grid
        grid[y][x] = next(iter(candidates))

        # Update the queue
        for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            yy = y + dy
            xx = x + dx

            if yy < 0 or yy >= len(grid):
                continue

            row = grid[yy]
            if xx < 0 or xx >= len(row):
                continue

            node = row[xx]
            if node != 0:
                continue

            item = (yy, xx)
            if item in queue:
                continue

            queue.append(item)

    return grid


##
# Part A
##
filename = "test.txt" #"input_a.txt"
with open(filename) as f:
    _raw_input = f.read()

_edge_map = parse_input(_raw_input)
_grid = solve_grid(_edge_map)

_grid_size = determine_size(_edge_map)
_mid_point = _grid_size // 2

print("Part A:", _grid[_mid_point][_mid_point])


##
# Part B
##
def get_coords(grid: Grid, node: int) -> Coords:
    for y, row in enumerate(grid, start=1):
        for x, cell in enumerate(row, start=1):
            if cell != node:
                continue

            return y, x

    raise ValueError("Could not find requested node")


type TransformFn = Callable[[Coords], Coords]


def _transform_fn(
    offset: Coords = (0, 0),
    rotation: tuple[int, int, int, int] = (0, 0, 0, 0),
    flip: bool = False,
) -> TransformFn:
    def transform(coords: Coords) -> Coords:
        # Apply flip
        if flip:
            coords = (coords[1], coords[0])

        # Apply rotation
        yy, yx, xx, xy = rotation
        y = yy * coords[0] + yx * coords[1]
        x = xy * coords[0] + xx * coords[1]
        coords = (y, x)

        # Apply offset
        coords = (coords[0] + offset[0], coords[1] + offset[1])

        return coords

    return transform


def get_transformation(grid: Grid, known_coords: dict[int, Coords]) -> TransformFn:
    if any(x not in known_coords for x in [1, 2, 3]):
        raise ValueError("Known coords not correct, expected to have nodes 1, 2, and 3")

    for flip in [False, True]:
        for rotation in (
            (0, 0, 0, 0),  # 0deg
            (1, 0, 1, 0),  # -90deg
            (1, 1, 1, -1),  # -180deg
            (0, 1, 0, -1),  # -270deg
        ):
            transform = _transform_fn(rotation=rotation, flip=flip)

            # Determine the offset
            actual_a = transform(get_coords(grid, 1))
            expected_a = known_coords[1]

            offset = (expected_a[0] - actual_a[0], expected_a[1] - actual_a[1])

            # Re-create the transform fn with the found offset
            transform = _transform_fn(offset=offset, rotation=rotation, flip=flip)

            # Then ensure the other nodes match their coordinates
            match = True
            for node, expected_coords in known_coords.items():
                actual_coords = transform(get_coords(grid, node))
                if actual_coords != expected_coords:
                    match = False
                    break

            if match:
                return transform

    raise ValueError()


_target_node = 2026
_known_coords = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

if filename.startswith("test"):
    _target_node = 7
    _known_coords = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 22),
    }

print("Part B:", get_transformation(_grid, _known_coords)(get_coords(_grid, _target_node)))
