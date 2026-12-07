#!/usr/bin/env python3
"""AoC 2026, day 2."""

from collections import Counter

from aocd.get import get_puzzle

ORDER = {char: index for index, char in enumerate('roygbv')}


def get_distance(target: str, source: str) -> int:
    diff = ORDER[target] - ORDER[source]
    if diff == 0:
        distance = 6
    elif diff > 0:
        distance = diff
    else:
        distance = 6 + diff
    return distance


def part_1(input: str):
    total_distance = 0
    prev = 'r'
    for i in input:
        total_distance += get_distance(target=i, source=prev)
        prev = i
    result = total_distance
    return result


def part_2(input: str):
    counter = Counter(input)
    result = 0
    prev = 'r'
    # rearranged = ""
    while counter:
        max_distance = 0
        next_target: str
        for char in counter:
            dist = get_distance(char, prev)
            if dist > max_distance:
                max_distance = dist
                next_target = char

        # rearranged = rearranged + next_target * counter[next_target]
        result += max_distance + 6 * (counter[next_target] - 1)
        counter.pop(next_target)
        prev = next_target
        # print(result)
    # print(rearranged)
    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=2)
    print('Example:', part_1('roygbv'))
    print('Example:', part_1('vbgyor'))
    print('Example:', part_1('vvvvvv'))
    print('Solution part 1:', part_1(input=puzzle.input_data))
    print('Example:', part_2('vrvbvg'))
    print('Example:', part_2('groovyyoyo'))
    print('Example:', part_2('roygbvroygbvroygbv'))
    print('Solution part 2:', part_2(input=puzzle.input_data))
