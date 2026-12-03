# Rewritten from aoc_day6.py
import numpy as np

EXPECTED1 = 4277556
EXPECTED2 = 3263827


def part1(data: str):
    text = [row.split() for row in data.split("\n")]
    numbers, operations = np.array(text[:-1]).astype("int64").T, text[-1]

    total = 0
    for row, operation in zip(numbers, operations):
        if operation == "*":
            total += np.prod(row)
        elif operation == "+":
            total += np.sum(row)
    return int(total)


def part2(data: str):
    text = data.split("\n")
    text = [i[::-1] for i in text if i]
    matrix = np.array([[char for char in row] for row in text])

    total = 0
    numbers = []
    for c in range(matrix.shape[1]):
        number = "".join(matrix[:-1, c]).strip()
        if number:
            number = int(number)
            numbers.append(number)
        operation = "".join(matrix[-1, c]).strip()
        if operation:
            total += np.prod(numbers) if operation == "*" else np.sum(numbers)
            numbers = []
    return int(total)
