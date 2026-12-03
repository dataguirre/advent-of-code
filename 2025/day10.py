# Rewritten from aoc_day10.py
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

EXPECTED1 = 7
EXPECTED2 = 33


def parse(data: str):
    manuals = []
    for manual_machine in data.split("\n"):
        manual_machine = manual_machine.split(" ")
        indicator = tuple(manual_machine[0][1:-1])
        buttons = []
        for button in manual_machine[1:-1]:
            button = eval(button)
            if isinstance(button, int):
                button = (button,)
            buttons.append(button)
        joltage_req = eval(manual_machine[-1].replace("{", "(").replace("}", ")"))
        manuals.append((indicator, buttons, joltage_req))
    return manuals


def press_button(indicator: tuple, button: tuple) -> tuple:
    new_indicator = list(indicator)
    for i in button:
        new_indicator[i] = "." if indicator[i] == "#" else "#"
    return tuple(new_indicator)


def solve_machine(target_indicator: tuple, buttons: list) -> int:
    indicator = tuple("." for _ in target_indicator)
    memo = {indicator}
    indicators = [indicator]
    c = 0
    while indicators:
        new_indicators = []
        for indicator, button in itertools.product(indicators, buttons):
            new_indicator = press_button(indicator, button)
            if new_indicator == target_indicator:
                return c + 1
            if new_indicator not in memo:
                memo.add(new_indicator)
                new_indicators.append(new_indicator)
        c += 1
        indicators = new_indicators
    return "ERROR"


def part1(data: str):
    min_ = 0
    for target_indicator, buttons, joltage_req in parse(data):
        min_ += solve_machine(target_indicator, buttons)
    return min_


def min_sum_coefficients(target, buttons):
    new_buttons = []
    for button in buttons:
        new_button = [0] * len(target)
        for i in button:
            new_button[i] += 1
        new_buttons.append(new_button)
    basis_vectors = new_buttons

    target = np.array(target)
    basis = np.array(basis_vectors).T

    n_vars = len(basis_vectors)

    c = np.ones(n_vars)

    A_eq = basis
    b_eq = target
    constraints = LinearConstraint(A_eq, b_eq, b_eq)  # Ax=b

    bounds = Bounds(lb=0, ub=np.inf)

    result = milp(c=c, constraints=constraints, bounds=bounds, integrality=np.ones(n_vars))

    if result.success:
        return result.x.round().sum()
    else:
        return None


def part2(data: str):
    min_ = 0
    for _, buttons, target_counter in parse(data):
        min_ += min_sum_coefficients(list(target_counter), buttons)
    return int(min_)
