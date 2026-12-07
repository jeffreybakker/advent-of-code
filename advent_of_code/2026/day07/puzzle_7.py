from pathlib import Path

type Coords = tuple[int, int]
type State = dict[str, Coords | None]


class UnknownLocationException(BaseException):
    unknowns: list[str]
    def __init__(self, unknowns: list[str]):
        self.unknowns = unknowns


def parse_instructions(raw_text: str) -> dict[str, str]:
    result = dict()

    raw_text = raw_text.strip()
    for line in raw_text.split("\n"):
        line = line.strip()
        target, instruction = line.split(" is ")

        result[target.strip()] = instruction.strip()

    return result


def apply_instruction(state: State, target_node: str, instruction: str) -> State:
    state = dict(state)  # create a copy

    if "at" in instruction:
        instruction = instruction.lstrip("at").strip()
        y, x = map(int, instruction.split(",", maxsplit=1))
        state[target_node] = (y, x)
    elif "from" in instruction:
        offset, other = instruction.split(" from ")
        if other not in state or state[other] is None:
            raise UnknownLocationException([other])

        dy, dx = map(int, offset.split(",", maxsplit=1))
        y, x = state[other]
        state[target_node] = (y + dy, x + dx)
    elif "between" in instruction:
        instruction = instruction.lstrip("between").strip()
        other_a, other_b = instruction.split(" and ", maxsplit=1)
        if other_a not in state or other_b not in state:
            raise UnknownLocationException([other_a, other_b])

        ay, ax = state[other_a]
        by, bx = state[other_b]
        state[target_node] = ((ay + by) // 2, (ax + bx) // 2)
    else:
        raise ValueError(f"Unknown instruction: {target_node} is {instruction}")

    return state


def solve(target_node: str, instructions: dict[str, str]) -> State:
    state = {}
    queue = [target_node]
    while len(queue) > 0:
        # Get the front of the queue
        current = queue[0]

        # Skip if it is already known in the state
        if current in state:
            queue.pop(0)
            continue

        if current not in instructions:
            raise ValueError(f"No instructions found for node: {current}")

        try:
            state = apply_instruction(state, current, instructions[current])
            queue.pop(0)
        except UnknownLocationException as e:
            for unknown in e.unknowns:
                queue.insert(0, unknown)
            continue

    return state


##
# Part A
##
with open(Path(__file__).parent / "input_a.txt") as f:
    _instr = parse_instructions(f.read())

_final_state = solve("SHOVEL", _instr)
print("Part A:", _final_state["SHOVEL"])


##
# Part B
##
_final_state = solve("X", _instr)
print("Part B:", _final_state["X"])
