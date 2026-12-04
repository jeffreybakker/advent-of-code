from itertools import batched

from tqdm import tqdm


def substr_matches_pattern(substr: str, pattern: str) -> tuple[bool, str]:
    if len(substr) > len(pattern):
        raise ValueError("Substring is longer than pattern")

    if len(pattern) == 0:
        raise ValueError("Got pattern of length 0")

    updated_pattern = str(pattern)
    for index, (code_char, pattern_char) in enumerate(zip(substr, pattern, strict=False)):
        # We don't care about anything if the code character is a wildcard
        if code_char == "?":
            continue

        # If the pattern character is a wildcard, but the code isn't, then we want to
        # match the code in the updated pattern
        if pattern_char == "?":
            updated_pattern = updated_pattern[:index] + code_char + updated_pattern[index + 1:]
            continue

        # Otherwise, we expect the two to match
        if code_char != pattern_char:
            return False, pattern  # return the old pattern to be sure

    return True, updated_pattern


def code_matches_pattern(target_code: str, pattern: str) -> tuple[bool, str]:
    # Walk through the entire target code, updating the pattern wildcards along the way
    for substr in batched(target_code, n=len(pattern)):
        is_match, pattern = substr_matches_pattern("".join(substr), pattern)
        if not is_match:
            return False, pattern

    return True, pattern



def get_shortest_instruction(target_code: str) -> str:
    # Increase the pattern length until we've found a solution
    for pattern_length in range(1, len(target_code) + 1):
        pattern = target_code[:pattern_length]
        is_match, updated_pattern = code_matches_pattern(target_code, pattern)
        if is_match:
            return updated_pattern

    raise ValueError("No pattern found")


##
# Part A
##
with open("input_a.txt", "r") as f:
    target_codes = [
        clean_line
        for line in f.readlines()
        if (clean_line := line.strip())
    ]

total = 0
for _target_code in tqdm(target_codes):
    total += len(get_shortest_instruction(_target_code))

print("Part A:", total)


##
# Part B
##
_target_code = "".join(target_codes)
print("Part B:", len(get_shortest_instruction(_target_code)))
