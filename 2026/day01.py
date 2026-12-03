# Paste the example into data/day01_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/day01_example2.txt
EXPECTED1 = 186276
EXPECTED2 = 193050


def parse(data: str) -> list[str]:
    return data.splitlines()


from collections import Counter


# Time spent: 5m (O(nlogn))
def part1(data: str):
    lines = parse(data)
    counter = Counter(lines)
    result = 1
    for num, _ in counter.most_common()[:3]:
        result *= int(num)
    return result


# Time spent: ~2m (O(nlogn))
def part2(data: str):
    lines = parse(data)
    counter = Counter(lines)
    result = 1
    for num, _ in counter.most_common()[-3:]:
        result *= int(num)
    return result
