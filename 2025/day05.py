# Rewritten from aoc_day5.py
from collections import deque

EXPECTED1 = 3
EXPECTED2 = 14


def parse(data: str):
    fresh_ids_ranges, ingredients = data.split("\n\n")
    return fresh_ids_ranges.split("\n"), ingredients.split("\n")


def part1(data: str):
    fresh_ids_ranges, ingredients = parse(data)
    fresh_ingredients = 0
    for ingredient in ingredients:
        for fresh_ids_range in fresh_ids_ranges:
            low, high = map(int, fresh_ids_range.split("-"))
            if low <= float(ingredient) <= high:
                fresh_ingredients += 1
                break
    return fresh_ingredients


def get_eff_day2(ranges):
    ranges = sorted(ranges.copy())
    queue = deque(ranges)
    lo, hi = queue.popleft()
    total = 0
    while True:
        lo_new, hi_new = queue.popleft()
        if lo_new > hi:  # no está contenido
            total += hi - lo + 1
            lo, hi = lo_new, hi_new
        if hi <= hi_new:
            hi = hi_new
        if not len(queue):
            total += hi - lo + 1
            break
    return total


def part2(data: str):
    fresh_ids_ranges, _ = parse(data)
    ranges = sorted([tuple(map(int, fresh_ids_range.split("-"))) for fresh_ids_range in fresh_ids_ranges])
    return get_eff_day2(ranges)
