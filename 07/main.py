#!/usr/bin/env python3
"""AoC 2026, day 7."""

from collections import defaultdict, deque
from dataclasses import dataclass

import numpy as np
from aocd.get import get_puzzle


def part_1(input: str, goal: str = 'SHOVEL'):
    locations: dict[str, tuple[int, int]] = {}
    rules = {}
    for line in input.splitlines():
        match line.split():
            case [target, 'is', 'at', coords_str]:
                x_str, y_str = coords_str.split(',')
                locations[target] = (int(x_str), int(y_str))
            case [target, 'is', 'between', loc_a, 'and', loc_b]:
                rules[target] = (loc_a, loc_b)
            case [target, 'is', coord_diff, 'from', loc]:
                x_diff_str, y_diff_str = coord_diff.split(',')
                rules[target] = (int(x_diff_str), int(y_diff_str), loc)

    levels = {goal: 0}
    resolve_dependencies_queue = deque()
    resolve_dependencies_queue.append(goal)

    while resolve_dependencies_queue:
        target = resolve_dependencies_queue.popleft()
        rule = rules[target]
        match rule:
            case (x_diff, y_diff, loc):
                if loc not in locations:
                    levels[loc] = levels[target] + 1
                    resolve_dependencies_queue.append(loc)
            case (loc_a, loc_b):
                if loc_a not in locations:
                    levels[loc_a] = levels[target] + 1
                    resolve_dependencies_queue.append(loc_a)
                if loc_b not in locations:
                    levels[loc_b] = levels[target] + 1
                    resolve_dependencies_queue.append(loc_b)

    max_level = 0
    dependencies_rounds = defaultdict(set)
    for dependency, level in levels.items():
        dependencies_rounds[level].add(dependency)
        max_level = max(max_level, level)

    for level in range(max_level, -1, -1):
        for dependency in dependencies_rounds[level]:
            rule = rules[dependency]
            match rule:
                case (x_diff, y_diff, loc):
                    x, y = locations[loc]
                    locations[dependency] = (x + x_diff, y + y_diff)
                case (loc_a, loc_b):
                    x_a, y_a = locations[loc_a]
                    x_b, y_b = locations[loc_b]
                    locations[dependency] = ((x_a + x_b) // 2, (y_a + y_b) // 2)

    result = locations[goal]
    return result


@dataclass
class ShiftRule:
    target: str
    dx: int
    dy: int
    source: str

    def __iter__(self):
        yield self.target
        yield self.dx
        yield self.dy
        yield self.source


@dataclass
class BetweenRule:
    between: str
    a: str
    b: str

    def __iter__(self):
        yield self.between
        yield self.a
        yield self.b


def part_2(input: str):
    goal = 'X'

    known_locations: dict[str, tuple[int, int]] = {}
    all_locations = set()
    rules = []
    for line in input.splitlines():
        match line.split():
            case [target, 'is', 'at', coords_str]:
                x_str, y_str = coords_str.split(',')
                known_locations[target] = (int(x_str), int(y_str))
                all_locations.add(target)
            case [target, 'is', 'between', loc_a, 'and', loc_b]:
                rule = BetweenRule(target, loc_a, loc_b)
                rules.append(rule)
                all_locations.update((target, loc_a, loc_b))
            case [target, 'is', coord_diff, 'from', loc]:
                x_diff_str, y_diff_str = coord_diff.split(',')
                rule = ShiftRule(target, int(x_diff_str), int(y_diff_str), loc)
                rules.append(rule)
                all_locations.add(loc)
                all_locations.add(target)

    sorted_locs = sorted(all_locations)
    columns = {target: idx for idx, target in enumerate(sorted_locs)}

    # two coordinates per each vector
    variables = 2 * len(all_locations)
    equations = (len(rules) + len(known_locations)) * 2
    matrix = np.zeros((equations, variables))
    right = np.zeros((equations,))
    for i, rule in enumerate(rules):
        match rule:
            case ShiftRule(loc_target, x_diff, y_diff, loc_source):
                j = columns[loc_target]
                matrix[2 * i, 2 * j] = 1  # x equation
                matrix[2 * i + 1, 2 * j + 1] = 1  # y equation
                j = columns[loc_source]
                matrix[2 * i, 2 * j] = -1  # x equation
                matrix[2 * i + 1, 2 * j + 1] = -1  # y equation
                right[2 * i] = x_diff
                right[2 * i + 1] = y_diff
            case BetweenRule(loc_between, loc_a, loc_b):
                j = columns[loc_a]
                matrix[2 * i, 2 * j] = 1 / 2  # x equation
                matrix[2 * i + 1, 2 * j + 1] = 1 / 2  # y equation
                j = columns[loc_b]
                matrix[2 * i, 2 * j] = 1 / 2  # x equation
                matrix[2 * i + 1, 2 * j + 1] = 1 / 2  # y equation
                j = columns[loc_between]
                matrix[2 * i, 2 * j] = -1  # x equation
                matrix[2 * i + 1, 2 * j + 1] = -1  # y equation
                # right part is zero
    for idx, (target, (x, y)) in enumerate(known_locations.items()):
        j = columns[target]
        i = 2 * len(rules) + 2 * idx
        matrix[i, 2 * j] = 1
        right[i] = x
        matrix[i + 1, 2 * j + 1] = 1
        right[i + 1] = y

    solution, _, _, _ = np.linalg.lstsq(matrix, right)
    j = columns[goal]
    result = (solution[2 * j], solution[2 * j + 1])

    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=7)
    part_1_examples_count = None
    for idx, ex in enumerate(puzzle.examples[:part_1_examples_count], 1):
        print('Ex', idx, 'result', part_1(ex.input_data))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    # for idx, ex in enumerate(puzzle.examples[part_1_examples_count:], part_1_examples_count + 1):
    #     print('Ex', idx, 'result', part_2(ex.input_data))
    print('Solution part 2:', part_2(input=puzzle.input_data))
