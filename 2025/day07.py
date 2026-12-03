# Rewritten from aoc_day7.py
EXPECTED1 = 21
EXPECTED2 = 40


def part1(data: str):
    text_ = [row for row in data.split("\n") if row]
    ray_positions = {text_[0].index("S")}
    total = 0
    for row in text_[1:]:
        splitters = set(i for i, element in enumerate(row) if element == "^")
        if not splitters:
            continue
        new_ray_positions = set()
        for ray_position in ray_positions:
            if ray_position in splitters:
                total += 1
                new_ray_positions.add(ray_position - 1)
                new_ray_positions.add(ray_position + 1)
            else:
                new_ray_positions.add(ray_position)
        ray_positions = new_ray_positions
    return total


def part2(data: str):
    text_ = [row for row in data.split("\n") if row]
    counter = {}
    counter[text_[0].index("S")] = 1

    ray_positions = {text_[0].index("S")}
    for level, row in enumerate(text_[1:], start=1):
        splitters = set(i for i, element in enumerate(row) if element == "^")
        if not splitters:
            continue
        new_ray_positions = set()
        for ray_position in ray_positions:
            if ray_position in splitters:
                new_ray_positions.add(ray_position - 1)
                new_ray_positions.add(ray_position + 1)
            else:
                new_ray_positions.add(ray_position)
        new_row = "".join("|" if i in new_ray_positions else chr_ for i, chr_ in enumerate(row))
        new_counter = {}
        for i, chr_ in enumerate(new_row):
            if chr_ == "|" and i - 1 >= 0 and new_row[i - 1] == "^" and i + 1 < len(new_row) and new_row[i + 1] == "^":
                new_counter[i] = counter.get(i - 1, 0) + counter.get(i + 1, 0) + counter.get(i, 0)
            elif chr_ == "|" and i - 1 >= 0 and new_row[i - 1] == "^":
                new_counter[i] = counter.get(i - 1, 0) + counter.get(i, 0)
            elif chr_ == "|" and i + 1 < len(new_row) and new_row[i + 1] == "^":
                new_counter[i] = counter.get(i + 1, 0) + counter.get(i, 0)
            elif chr_ == "|":
                new_counter[i] = counter.get(i, 0)
        counter = new_counter
        ray_positions = new_ray_positions
    return sum(counter.values())
