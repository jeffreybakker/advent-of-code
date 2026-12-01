from collections import defaultdict

ids = []
with open("input_a.txt") as f:
    for line in f.readlines():
        line = line.strip()
        if not line:
            continue

        ids.append(int(line))


##
# PART A
##
id_counts: dict[int, int] = defaultdict(int)
for id in ids:
    id_counts[id] += 1

sorted_pairs = sorted(
    id_counts.items(),
    key=lambda pair: pair[1],
    reverse=True,
)

result = 1  # 1 is the identity of multiplication
for idx, (id, count) in enumerate(sorted_pairs):
    if idx > 2:
        break

    result *= id

print("Part A:", result)


##
# PART B
##
result = 1  # 1 is the identity of multiplication
for idx, (id, count) in enumerate(reversed(sorted_pairs)):
    if idx > 2:
        break

    result *= id

print("Part B:", result)

