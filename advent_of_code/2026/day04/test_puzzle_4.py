import pytest

from .puzzle_4 import *

samples: dict[str, int] = {
    "rgbrgbrgbr": 3,
    "?rv": 2,
    "o??v???y": 5,
    "??bg?v??": 4,
    "??b?????": 1,
    "???": 1,
}


@pytest.mark.parametrize(
    ["target", "expected_length"],
    samples.items(),
)
def test_shortest_instruction(target: str, expected_length: int) -> None:
    instr = get_shortest_instruction(target)
    assert len(instr) == expected_length
