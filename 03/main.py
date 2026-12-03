#!/usr/bin/env python3
"""AoC 2026, day 3."""

from aocd.get import get_puzzle


def parse(input: str) -> list[list[bool]]:
    parsed = []
    for line in input.splitlines():
        row = [c == "#" for c in line]
        parsed.append(row)
    return parsed


def part_1(input: str):
    parsed = parse(input)
    result = 0
    for i, row in enumerate(parsed):
        for j, val in enumerate(row):
            if not val:
                continue

            for side_len in range(1, min(len(parsed) - i, len(row) - j)):
                if (
                    row[j + side_len]
                    and parsed[i + side_len][j]
                    and parsed[i + side_len][j + side_len]
                ):
                    result += 1
    return result


type Coord = tuple[int, int]


def parse_part_2(input: str) -> list[Coord]:
    trees = []
    for i, line in enumerate(input.splitlines()):
        for j, c in enumerate(line):
            if c == "#":
                trees.append((i, j))
    return trees


def part_2(input: str):
    parsed = parse_part_2(input)
    trees_set = set(parsed)
    result = 0
    for idx, (i_1, j_1) in enumerate(parsed):
        for i_2, j_2 in parsed[idx + 1 :]:
            diff_i = i_2 - i_1
            diff_j = j_2 - j_1
            if (
                i_1 + diff_j,
                j_1 - diff_i,
            ) in trees_set and (
                i_2 + diff_j,
                j_2 - diff_i,
            ) in trees_set:
                result += 1
    return result // 2


if __name__ == "__main__":
    puzzle = get_puzzle(year=2026, day=3)
    for idx, ex in enumerate(puzzle.examples[:10], 1):
        print("Ex", idx, "result", part_1(ex.input_data))

    print("Solution part 1:", part_1(input=puzzle.input_data))

    for idx, ex in enumerate(puzzle.examples[10:], 11):
        print("Ex", idx, "result", part_2(ex.input_data))
    print("Solution part 2:", part_2(input=puzzle.input_data))
