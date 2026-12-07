#!/usr/bin/env python3
"""AoC 2026, day 5."""

import itertools
from collections import deque
from collections.abc import Callable
from functools import partial

from aocd.get import get_puzzle


def mult(val: int, input: int) -> int:
    return input * val


def div(val: int, input: int) -> int:
    return input // val


def append(val: int, input: int) -> int:
    return input * 10 + val


def replace_digits(source: str, target: str, input: int) -> int:
    return int(str(input).replace(source, target))


def parse_commands(input: str) -> list[Callable[[int], int]]:
    commands = []
    for command_str in input.split():
        command_str = command_str.strip('[]')
        if '*' in command_str:
            commands.append(partial(mult, int(command_str[1:])))
        elif '/' in command_str:
            commands.append(partial(div, int(command_str[1:])))
        elif '->' in command_str:
            source, target = command_str.split('->')
            commands.append(partial(replace_digits, source, target))
        elif command_str == 'oct':
            commands.append(lambda x: int(oct(x)[2:]))
        elif command_str == 'bksp':
            commands.append(lambda x: x // 10)
        else:
            commands.append(partial(append, int(command_str)))

    return commands


def part_1(input: str):
    commands = parse_commands(input)
    start_value = 0
    results = set()
    for f1, f2, f3 in itertools.product(commands, commands, commands):
        results.add(f3(f2(f1(start_value))))
    result = sum(results)
    return result


def part_2(input: str):
    commands = parse_commands(input)
    queue = deque[int]()
    queue.append(0)
    results = set()
    visited = set()
    while queue:
        val = queue.popleft()
        for command in commands:
            result = command(val)

            if result > 9999:  # Safety feature :)
                continue

            results.add(result)
            if result not in visited and result != val:
                queue.append(result)
        visited.add(val)
    result = sum(results)
    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=5)
    part_1_examples_count = -1
    print('Ex result', part_1(input='[9] [*9] [/2] [1->9] [oct] [bksp]'))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    print('Ex result', part_2(input='[9] [*9] [/2] [1->9] [oct] [bksp]'))
    print('Solution part 2:', part_2(input=puzzle.input_data))
