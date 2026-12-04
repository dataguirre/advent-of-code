# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 16
EXPECTED2 = 16


def parse(data: str) -> list[str]:
    return data.splitlines()


# Time spent: 20min (O(inf) Dx)
# Could've deleted this and leave the eff only,
# but keeping it as a monument to peak stupidity.
def part1(data: str):
    lines = parse(data)
    total = 0
    for line in lines:
        total += min_instructions(line)
    return total


import itertools  # bullsh... :(
import math


def min_instructions(barcode):
    min_colors = set(barcode)
    min_colors.discard("?")
    if len(min_colors) <= 1:
        return 1
    min_instructions = None
    for repeat in range(len(min_colors), len(barcode) + 1):
        for comb in itertools.product(min_colors, repeat=repeat):
            if len(set(comb)) != len(min_colors):
                continue
            possible_barcode = comb * (math.ceil(len(barcode) / len(comb)))
            if is_valid_barcode(barcode, possible_barcode):
                min_instructions = len(comb)
                break
        if min_instructions is not None:
            break
    return min_instructions


def is_valid_barcode(barcode, possible_barcode):
    if len(barcode) > len(possible_barcode):
        return False
    for i, j in zip(barcode, possible_barcode):
        if i == "?":
            continue
        elif i != j:
            return False
    return True


# TIme spent: Prob 4h... but finally !!!!! :')
def part2(data: str):
    lines = parse(data)
    total = min_instructions_eff("".join(lines))
    return total


def min_instructions_eff(barcode):
    min_colors = set(barcode)
    min_colors.discard("?")
    if len(min_colors) <= 1:
        return 1
    for level in range(1, len(barcode) + 1):
        is_possible = True
        for g in range(level):
            colors = set(barcode[g::level])
            colors.discard("?")
            if len(colors) > 1:
                is_possible = False
                break
        if is_possible:
            return level
    return level
