# Rewritten from aoc_day8.py
import numpy as np

EXPECTED1 = 40
EXPECTED2 = 25272


def connect(data: str):
    """Yields (box1, box2, circuits) every time two boxes are connected, closest first."""
    boxes = [tuple([int(pos) for pos in box.split(",")]) for box in data.split("\n")]
    boxes_with_d = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            d = np.sum((np.array(boxes[i]) - np.array(boxes[j])) ** 2) ** (1 / 2)
            boxes_with_d.append((boxes[i], boxes[j], d))
    boxes_with_d = sorted(boxes_with_d, key=lambda x: x[2])
    visited = {box: i for i, box in enumerate(boxes)}
    circuits = {circuit: {box} for box, circuit in visited.items()}
    for box1, box2, _ in boxes_with_d:
        if visited[box1] != visited[box2]:
            circuit1 = visited[box1]
            boxes_in_circuit1 = circuits[circuit1]
            boxes_in_circuit2 = circuits.pop(visited[box2])
            for box in boxes_in_circuit2:
                visited[box] = circuit1
            circuits[circuit1] = boxes_in_circuit1.union(boxes_in_circuit2)
        yield box1, box2, circuits


def part1(data: str):
    # The example connects the 10 closest pairs, the real input the 1000 closest.
    n_connections = 10 if len(data.split("\n")) == 20 else 1000
    for n, (_, _, circuits) in enumerate(connect(data), start=1):
        if n == n_connections:
            break
    result = sorted(circuits.values(), key=len, reverse=True)[:3]
    total = 1
    for i in result:
        total *= len(i)
    return total


def part2(data: str):
    for box1, box2, circuits in connect(data):
        if len(circuits) == 1:
            return box1[0] * box2[0]
