# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 4268
EXPECTED2 = 35332647


def parse(data: str) -> list[str]:
    return data.splitlines()


# %%

import itertools


# Time spent (28min)
# Could've refactored this and have everything in terms of second approach
# but keeping it to remind me its very important to read carefully.
def part1(data: str) -> int:
    lines = parse(data)
    buttons = lines[0].replace("[", "").replace("]", "").split(" ")
    numbers_visited = {0}
    for comb in itertools.product(buttons, repeat=3):
        number = 0
        for button in comb:
            number = calculate(number, button)
        numbers_visited.add(number)
    return sum(numbers_visited)


def calculate(number: int, button: str) -> int:
    if "*" in button:
        number *= int(button[1:])
    elif "/" in button:
        # Incredible this works for part 1!!! AoC author is so evil...
        number = number / int(button[1:])
    elif "oct" in button:
        number = oct(number)[2:]
    elif "bksp" in button:
        number = str(number)[:-1]
        number = number if len(number) else 0
    elif "->" in button:
        number = str(number).replace(*button.split("->"))
    else:
        number = str(number) + button
    return int(number)


# %%

from collections import deque


# Time spent: 1h. I already knew the approach, but I forgot to do
# "math.floor" or "//" to the "/" button :'D. READ the instructions!!!!
def part2(data: str) -> int:
    lines = parse(data)
    buttons = lines[0].replace("[", "").replace("]", "").split(" ")
    numbers_visited = {0}
    queue = deque([0])
    while len(queue) > 0:
        current = queue.popleft()
        for button in buttons:
            number = calculate2(current, button)
            if number not in numbers_visited:
                numbers_visited.add(number)
                queue.append(number)
    return sum(numbers_visited)


def calculate2(number: int, button: str) -> int:
    if "*" in button:
        candidate = number * int(button[1:])
    elif "/" in button:
        # Incredible... "//" instead of "/"...
        candidate = number // int(button[1:])
    elif "oct" in button:
        candidate = oct(number)[2:]
    elif "bksp" in button:
        candidate = str(number)[:-1]
        candidate = candidate if len(candidate) else 0
    elif "->" in button:
        candidate = str(number).replace(*button.split("->"))
    else:
        candidate = str(number) + button

    if len(str(candidate)) <= 4:
        number = candidate

    number = int(number)
    return number
