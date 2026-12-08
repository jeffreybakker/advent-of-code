from dataclasses import dataclass
from itertools import count
from pathlib import Path


@dataclass
class PasswordSpec:
    seed: str
    start: int
    length: int


def parse_input(raw_text: str) -> PasswordSpec:
    lines = raw_text.strip().split("\n")
    if len(lines) != 3:
        raise ValueError("Expected password spec of 3 lines")

    return PasswordSpec(
        seed=lines[0].lstrip("Seed:").strip(),
        start=int(lines[1].lstrip("Password start:").strip()),
        length=int(lines[2].lstrip("Password length:").strip()),
    )



def generate_password(spec: PasswordSpec) -> str:
    password_start_index = spec.start - 1  # Correct for 0-indexing
    password_end_index = password_start_index + spec.length
    state = spec.seed

    for pointer in count(start=0):
        state += "".join(reversed(state[pointer:pointer+pointer+1]))

        if len(state) > password_end_index:
            break

    return state[password_start_index:password_end_index]


##
# Part A
##
with open(Path(__file__).parent / "input_a.txt") as f:
    _spec = parse_input(f.read())

print("Part A:", generate_password(_spec))
