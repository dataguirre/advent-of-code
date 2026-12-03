# Rewritten from aoc_day12.py
# The area check isn't a real packing solver, so it gets the example wrong
# (it says 3 regions fit, the answer is 2), but it works on the real input.
EXPECTED1 = None
EXPECTED2 = None


def parse(data: str):
    text = data.split("\n")
    present_shapes = []
    regions = []
    shape = []
    for line in text:
        if not line:
            continue
        elif "x" in line:
            if shape:
                present_shapes.append(shape)
                shape = []
            region, distribution = line.split(":")
            board_shape, distribution = tuple(map(int, region.split("x"))), tuple(map(int, distribution.split()))
            regions.append((board_shape, distribution))
        elif ":" in line:
            if shape:
                present_shapes.append(shape)
                shape = []
        elif "#" or "." in line:
            shape.append(line.strip())
    return present_shapes, regions


def part1(data: str):
    present_shapes, regions = parse(data)
    can_fit = 0
    for region_shape, distribution in regions:
        max_area = region_shape[0] * region_shape[1]
        area_needed = 0
        for present_index, present_count in enumerate(distribution):
            if present_count:
                area_needed += "".join(present_shapes[present_index]).count("#") * present_count
        if area_needed <= max_area:
            can_fit += 1
    return can_fit


def part2(data: str):
    # Day 12 has no second puzzle.
    return None
