#!/usr/bin/env python3
"""AoC 2026, day 9."""

from dataclasses import dataclass
from itertools import product

from aocd.get import get_puzzle


@dataclass(frozen=True)
class Neighbours:
    top: bool
    right: bool
    bottom: bool
    left: bool

    def __iter__(self):
        return iter((self.top, self.right, self.bottom, self.left))


def apply_deterministic_constraints(grid):
    corners = {'F', '7', 'J', 'L'}
    lines = {'-', '|'}
    obstruction = '#'
    unknown = '.'

    m = len(grid)
    n = len(grid[0])

    def get_blocking(i, j):
        return Neighbours(
            top=i == 0 or grid[i - 1][j] in {'J', 'L', '#', '-'},
            right=j == (n - 1) or grid[i][j + 1] in {'F', 'L', '#', '|'},
            bottom=i == (m - 1) or grid[i + 1][j] in {'F', '7', '#', '-'},
            left=j == 0 or grid[i][j - 1] in {'J', '7', '#', '|'},
        )

    blocking_to_trace = {
        Neighbours(True, True, False, False): '7',
        Neighbours(False, True, True, False): 'J',
        Neighbours(False, False, True, True): 'L',
        Neighbours(True, False, False, True): 'F',
        Neighbours(True, False, True, False): '-',
        Neighbours(False, True, False, True): '|',
    }

    def get_connections(i, j):
        return Neighbours(
            top=i != 0 and grid[i - 1][j] in {'F', '|', '7'},
            right=j != m - 1 and grid[i][j + 1] in {'J', '7', '-'},
            bottom=i != n - 1 and grid[i + 1][j] in {'J', 'L', '|'},
            left=j != 0 and grid[i][j - 1] in {'F', '-', 'L'},
        )

    connections_to_trace = {
        Neighbours(True, True, False, False): 'L',
        Neighbours(False, True, True, False): 'F',
        Neighbours(False, False, True, True): '7',
        Neighbours(True, False, False, True): 'J',
        Neighbours(True, False, True, False): '|',
        Neighbours(False, True, False, True): '-',
    }

    changed = True
    while changed:
        changed = False
        for i, j in product(range(m), range(n)):
            if grid[i][j] != unknown:
                continue
            neighbour_blocks = get_blocking(i, j)
            corner = blocking_to_trace.get(neighbour_blocks)
            if corner:
                grid[i][j] = corner
                changed = True
                continue

            neighbour_connects = get_connections(i, j)
            connection = connections_to_trace.get(neighbour_connects)
            if connection:
                grid[i][j] = connection
                changed = True


def get_time_to_print(grid):
    time_to_print = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    result = 0
    for i, row in enumerate(grid):
        for j, trace in enumerate(row):
            result += (1 + i * 1 + j * 1000) * time_to_print.get(trace, 0)
    return result


def part_1(input: str):
    grid = [list(line) for line in input.splitlines()]

    apply_deterministic_constraints(grid)

    # result_rows = [''.join(row) for row in grid]
    # result_grid = '\n'.join(result_rows)
    # print(result_grid)

    result = get_time_to_print(grid)

    return result


@dataclass(frozen=True)
class Point:
    i: int
    j: int

    def next(self, from_: 'Point', trace):
        connected = set()
        match trace:
            case '|':
                connected = {Point(self.i - 1, self.j), Point(self.i + 1, self.j)}
            case '-':
                connected = {Point(self.i, self.j - 1), Point(self.i, self.j + 1)}
            case 'F':
                connected = {Point(self.i + 1, self.j), Point(self.i, self.j + 1)}
            case 'L':
                connected = {Point(self.i - 1, self.j), Point(self.i, self.j + 1)}
            case 'J':
                connected = {Point(self.i - 1, self.j), Point(self.i, self.j - 1)}
            case '7':
                connected = {Point(self.i + 1, self.j), Point(self.i, self.j - 1)}
            case '#':
                raise ValueError
        connected.remove(from_)
        return connected.pop()


def part_2(input: str):
    grid = [list(line) for line in input.splitlines()]
    m = len(grid)
    n = len(grid[0])

    apply_deterministic_constraints(grid)

    options = {}
    for i, j in product(range(m), range(n)):
        pass

    assert grid[0][0] == 'F'
    start = Point(0, 0)
    next_ = Point(0, 1)
    visited = {start}
    trace = [start]

    result = None
    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=9)
    part_1_examples_count = None
    for idx, ex in enumerate(puzzle.examples[:part_1_examples_count], 1):
        print('Ex', idx, 'result', part_1(ex.input_data))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    for idx, ex in enumerate(puzzle.examples[:None], 1):
        print('Ex', idx, 'result', part_2(ex.input_data))
    print('Solution part 2:', part_2(input=puzzle.input_data))
