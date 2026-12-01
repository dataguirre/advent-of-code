# Paste the example into data/day01_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/day01_example2.txt
EXPECTED1 = 186276
EXPECTED2 = 193050


def parse(data: str) -> list[str]:
    return data.splitlines()


def part1(data: str):
    lines = parse(data)    
    from collections import Counter
    counter = Counter(lines)
    result = 1
    for num, _ in counter.most_common()[:3]:
        result*=int(num)
    return result


def part2(data: str):
    lines = parse(data)    
    from collections import Counter
    counter = Counter(lines)
    result = 1
    for num, _ in counter.most_common()[-3:]:
        result*=int(num)
    return result
