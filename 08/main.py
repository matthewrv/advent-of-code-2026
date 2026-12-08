#!/usr/bin/env python3
"""AoC 2026, day 8."""

from math import ceil, sqrt

from aocd.get import get_puzzle


def part_1(input: str):
    seed, password_start, password_length = [line.split(': ')[1] for line in input.splitlines()]
    password_start = int(password_start)
    password_length = int(password_length)
    result = seed
    idx = 1
    while len(result) < password_start + password_length:
        from_ = idx - 1
        to_ = from_ + idx
        result += result[from_:to_:][::-1]
        idx += 1
    return result[password_start - 1 : password_start + password_length - 1]


def part_2(input: str):
    seed, password_start, password_length = [line.split(': ')[1] for line in input.splitlines()]
    password_start = int(password_start)
    password_length = int(password_length)

    # equations:
    # sum_n = (a_1 + a_n) * n / 2
    # sum_n = (a_1 + a_1 + b * (n - 1)) * n / 2
    # sum_n = (2 * a_1 + b * (n - 1)) * n / 2
    #
    # if b == 1, a_1 == 1
    # sum_n = (2 + (n - 1)) * n / 2
    # sum_n = (n + 1) * n / 2 !!!! n is one-based
    # n^2 + n = 2 * sum_n
    # n^2 + n - 2 * sum_n = 9
    # D = 1 + 4 * 2 * sum_n = 1 + 8 * sum_n
    # n = (-1 + sqrt(1 + 8 * sum_n)) / 2

    def find_source_char(one_based_index):
        tail_char_idx = one_based_index - len(seed)
        if tail_char_idx <= 0:
            return seed[tail_char_idx - 1]  # -1 to turn one-based index to zero-based

        # print('tail_char_idx', tail_char_idx)
        d = 1 + 8 * tail_char_idx
        x = (-1 + sqrt(d)) / 2
        word_index = ceil(x)
        n = word_index - 1
        length_of_previous_words = n * (n + 1) // 2
        char_index = tail_char_idx - length_of_previous_words
        # print('word_index', word_index)
        # print('char_index', char_index)
        prev_word_index_start = word_index
        prev_word_char_index = word_index - char_index
        new_one_base_index = prev_word_index_start + prev_word_char_index
        return find_source_char(new_one_base_index)

    # sequence example
    # 1 2 3 4 5 6 7 8 | 1 | 3 2 | 5 4 3 | 7 6 5 4 | 1 8 7 6 5 | 2 3 1 8 7 6 | 3 4 5 2 3 1 8 7 | 7 3 4 5 2 3 1 8 | 5 6 7 3 4 5 2 3 1
    #                             ^
    #                   ^         word 3, char 1, one-based index 12, tail_char_idx = 4 (also one-based)
    #                   start of tail

    # test seed
    # seed = '12345678'
    # one_based_index = 12
    # print(find_source_char(one_based_index))

    shift = 100_000_000_000_000
    result = ''.join([find_source_char(shift + password_start + i) for i in range(password_length)])

    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=8)
    for idx, ex in enumerate(puzzle.examples[:None], 1):
        print('Ex', idx, 'result', part_1(ex.input_data))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    for idx, ex in enumerate(puzzle.examples[:None], 1):
        print('Ex', idx, 'result', part_2(ex.input_data))
    print('Solution part 2:', part_2(input=puzzle.input_data))
