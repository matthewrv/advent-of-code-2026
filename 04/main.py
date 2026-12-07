#!/usr/bin/env python3
"""AoC 2026, day 4."""

from aocd.get import get_puzzle


def find_barcode_instructions(barcode: str) -> str:
    pattern_len = 1
    instructions = barcode[0]
    i = 0
    j = 0
    while i < len(barcode):
        if barcode[i] == instructions[j] or barcode[i] == '?':
            i += 1
            j = (j + 1) % pattern_len
        elif instructions[j] == '?':
            instructions = instructions[:j] + barcode[i] + instructions[j + 1 :]
            i += 1
            j = (j + 1) % pattern_len
        else:
            pattern_len += 1
            instructions = barcode[:pattern_len]
            i = pattern_len
            j = 0
    # print(instructions, len(instructions))
    return instructions


def part_1(input: str):
    barcodes = input.splitlines()
    total_instructions = 0
    for barcode in barcodes:
        total_instructions += len(find_barcode_instructions(barcode))

    result = total_instructions
    return result


def part_2(input: str):
    barcode = ''.join(input.splitlines())
    instructions = find_barcode_instructions(barcode)
    return len(instructions)


EXAMPLE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""

EXAMPLE_PART_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=4)
    part_1_examples_count = -1
    print('Ex result', part_1(EXAMPLE))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    print('Ex result', part_2(EXAMPLE_PART_2))
    print('Solution part 2:', part_2(input=puzzle.input_data))
