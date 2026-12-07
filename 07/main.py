#!/usr/bin/env python3
"""AoC 2026, day 7."""

from collections import defaultdict, deque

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


def part_2(input: str):
    goal = 'X'
    locations: dict[str, tuple[int, int]] = {}
    rules = defaultdict(list)
    flat_rules = []
    for line in input.splitlines():
        match line.split():
            case [target, 'is', 'at', coords_str]:
                x_str, y_str = coords_str.split(',')
                locations[target] = (int(x_str), int(y_str))
            case [target, 'is', 'between', loc_a, 'and', loc_b]:
                rule = (target, loc_a, loc_b)
                for loc in rule:
                    rules[loc].append(rule)
                flat_rules.append(rule)
            case [target, 'is', coord_diff, 'from', loc]:
                x_diff_str, y_diff_str = coord_diff.split(',')
                rule = (target, int(x_diff_str), int(y_diff_str), loc)
                rules[target].append(rule)
                rules[loc].append(rule)
                flat_rules.append(rule)

    resolved = set(locations)
    levels = {goal: 0}
    resolve_dependencies_queue = deque()
    resolve_dependencies_queue.append(goal)

    rules_registry = rules.copy()
    while resolve_dependencies_queue:
        target = resolve_dependencies_queue.popleft()
        target_rules = rules_registry[target]
        if len(target_rules) == 1:
            rule = target_rules[0]
            match rule:
                case (loc_target, x_diff, y_diff, loc_source):
                    dependency_loc = loc_target if loc_target != target else loc_source
                    if dependency_loc not in resolved:
                        levels[dependency_loc] = levels[target] + 1
                        resolve_dependencies_queue.append(dependency_loc)
                    rules_registry[dependency_loc].remove(rule)
                case (loc_between, loc_a, loc_b):
                    dependency_locs = [loc for loc in (loc_between, loc_a, loc_b) if loc != target]
                    for loc in dependency_locs:
                        if loc not in resolved:
                            levels[loc_a] = levels[target] + 1
                            resolve_dependencies_queue.append(loc_a)
                        rules_registry[loc].remove(rule)
            resolved.add(target)
            rules_registry[target] = []
        else:
            if not (len(target_rules) == 0 and target in resolved):
                breakpoint()
                raise ValueError
    print(levels)
    print(resolve_dependencies_queue)

    print('Yey!')
    breakpoint()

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

    # Tried solving with linear system - didn't work out
    # columns = {target: idx for idx, target in enumerate(sorted(rules))}
    # rows = len(flat_rules) + len(locations)
    # matrix = np.zeros((rows * 2, len(columns) * 2))
    # right = np.zeros((rows * 2,))
    # for i, rule in enumerate(flat_rules):
    #     match rule:
    #         case (loc_target, x_diff, y_diff, loc_source):
    #             j = columns[loc_target]
    #             matrix[2 * i, 2 * j] = 1  # x equation
    #             matrix[2 * i + 1, 2 * j + 1] = 1  # y equation
    #             j = columns[loc_source]
    #             matrix[2 * i, 2 * j] = -1  # x equation
    #             matrix[2 * i + 1, 2 * j + 1] = -1  # y equation
    #             right[2 * i] = x_diff
    #             right[2 * i + 1] = y_diff
    #         case (loc_between, loc_a, loc_b):
    #             j = columns[loc_a]
    #             matrix[2 * i, 2 * j] = 1 / 2  # x equation
    #             matrix[2 * i + 1, 2 * j + 1] = 1 / 2  # y equation
    #             j = columns[loc_b]
    #             matrix[2 * i, 2 * j] = 1 / 2  # x equation
    #             matrix[2 * i + 1, 2 * j + 1] = 1 / 2  # y equation
    #             j = columns[loc_between]
    #             matrix[2 * i, 2 * j] = -1  # x equation
    #             matrix[2 * i + 1, 2 * j + 1] = -1  # y equation
    #             # right part is zero
    # for idx, (target, (x, y)) in enumerate(locations.items()):
    #     j = columns[target]
    #     i = 2 * len(flat_rules) + 2 * idx
    #     matrix[i, 2 * j] = 1
    #     right[i] = x
    #     matrix[i + 1, 2 * j + 1] = 1
    #     right[i + 1] = y

    # print(matrix.shape)
    # print(right.shape)
    # solution = np.linalg.lstsq(matrix, right)
    # print(right)
    # print(solution)
    # j = columns[goal]
    # result = (solution[2 * j], solution[2 * j + 1])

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
