# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 16
EXPECTED2 = 32


def parse(data: str) -> list[str]:
    return data.splitlines()


from itertools import cycle


# Time spent: ~10m (O(n))
def part1(data: str):
    lines = parse(data)
    program = iter(lines[0])
    next_waypoint = next(program)
    c = 0
    t = 0
    for waypoint in cycle("oygbvr"):
        c += 1
        if waypoint == next_waypoint:
            t += c
            c = 0
            next_waypoint = next(program, None)
        if next_waypoint is None:
            break
    return t


# Time spent: ~2m (O(nlogn)) But didn't submit
def part2(data: str):
    lines = parse(data)
    weights = {"r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1}
    arranged_program = "".join(sorted(lines[0], key=lambda x: weights[x], reverse=True))
    return part1(arranged_program)


# 1h < Time spent < 2h  (O(n)). Took more time than expected :'(. After 40min trying this, did the O(nlogn) solution...
def part2(data: str):
    program = parse(data)[0]
    input_colors = set(program)
    steps = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    max_step = max(steps[chr_] for chr_ in input_colors)
    return 6 * len(program) - max_step


# O(1) solution xd
def part2_xd(data: str):
    program = parse(data)[0]
    return f"The answer is one of these xd: {[6 * len(program), 6 * len(program) - 1, 6 * len(program) - 2, 6 * len(program) - 3, 6 * len(program) - 4, 6 * len(program) - 5]}"
