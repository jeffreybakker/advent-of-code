from .puzzle_8 import PasswordSpec, generate_password

def test_generate_password_example_part_a() -> None:
    spec = PasswordSpec(seed="abcde", start=60, length=8)

    assert generate_password(spec) == "dceacbed"


def test_generate_password_example_part_b() -> None:
    spec = PasswordSpec(seed="abcde", start=60+100000000000000, length=8)

    assert generate_password(spec) == "edebcaac"
