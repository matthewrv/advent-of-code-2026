#!/usr/bin/env python3
"""AoC 2026, day 1."""

from collections import Counter

from aocd.get import get_puzzle


def part_1(input: str):
    counter = Counter(input.splitlines())

    result = {counter.popitem() for _ in range(3)}
    min_item = min(result, key=lambda x: x[1])

    for item in counter.items():
        if item[1] > min_item[1]:
            result.remove(min_item)
            result.add(item)
            min_item = min(result, key=lambda x: x[1])

    print(result)
    return eval('*'.join(item[0] for item in result))


def part_2(input: str):
    counter = Counter(input.splitlines())

    result = {counter.popitem() for _ in range(3)}
    max_item = max(result, key=lambda x: x[1])

    for item in counter.items():
        if item[1] < max_item[1]:
            result.remove(max_item)
            result.add(item)
            max_item = max(result, key=lambda x: x[1])

    print(result)
    return eval('*'.join(item[0] for item in result))


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=1)

    print('Solution part 1:', part_1(input=puzzle.input_data))
    print('Solution part 2:', part_2(input=puzzle.input_data))
