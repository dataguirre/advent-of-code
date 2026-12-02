# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 16
EXPECTED2 = 32


def parse(data: str) -> list[str]:
    return data.splitlines()


def part1(data: str):
    lines = parse(data)
    program = iter(lines[0])
    next_waypoint = next(program)
    from itertools import cycle
    c = 0
    t = 0
    for waypoint in cycle("oygbvr"):
        c+=1
        if waypoint == next_waypoint:
            t += c
            c = 0
            next_waypoint = next(program, None)
        if next_waypoint is None:
            break
    return t

# Solution in O(nlogn)
def part2(data: str):
    lines = parse(data)
    weights = {"r": 6, "v": 5, "b": 4, "g": 3, "y": 2, "o": 1}
    arranged_program = "".join(sorted(lines[0],
                              key=lambda x: weights[x],
                              reverse=True))
    return part1(arranged_program)

# Solution in O(n). Took more time than expected :'(
def part2(data: str):
    program = parse(data)[0]
    input_colors = set(chr_ for chr_ in program)
    steps = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    max_step = max(steps[chr_] for chr_ in input_colors)
    return 6*len(program)-max_step

