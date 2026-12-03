# Rewritten from aoc_day9.py
from shapely.geometry import Polygon

EXPECTED1 = 50
EXPECTED2 = 24


def part1(data: str):
    positions = [tuple(map(int, position.split(","))) for position in data.strip().split("\n")]
    max_area = 0
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            x1, y1 = positions[i]
            x2, y2 = positions[j]
            b = abs(x1 - x2) + 1
            h = abs(y1 - y2) + 1
            area = b * h
            if area > max_area:
                max_area = area
    return max_area


def part2(data: str):
    positions = [tuple(map(int, position.split(",")))[::-1] for position in data.strip().split("\n")]
    polygon = Polygon(positions)
    max_area = 0
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            x1, y1 = positions[i]
            x2, y2 = positions[j]
            rectangle = Polygon([(x1, y1), (x1, y2), (x2, y2), (x2, y1)])

            b = abs(x1 - x2) + 1
            h = abs(y1 - y2) + 1
            area = b * h
            if polygon.covers(rectangle) and area > max_area:
                max_area = area
    return max_area
