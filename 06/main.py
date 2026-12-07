#!/usr/bin/env python3
"""AoC 2026, day 6."""

from collections import defaultdict, deque
from dataclasses import dataclass
from math import acos, cos, sin, sqrt

from aocd.get import get_puzzle


def parse_links(input: str) -> defaultdict[str, set[str]]:
    links = defaultdict(set)
    for line in input.splitlines():
        pole, connected_poles = line.split('-')
        connected_poles = connected_poles.split(',')
        for connected_pole in connected_poles:
            links[pole].add(connected_pole)
            links[connected_pole].add(pole)

    return links


def find_by_distance(links: dict[str, set[str]], root: str, path_len: int) -> set[str]:
    result = {root}
    visited = set[str]()
    for _ in range(path_len):
        temp = set()
        visited = visited.union(result)
        for pole in result:
            for connected_pole in links[pole]:
                if connected_pole not in visited:
                    temp.add(connected_pole)
        result = temp

    return result


def part_1(input: str):
    links = parse_links(input)
    corner_poles = [pole for pole, connected_poles in links.items() if len(connected_poles) == 2]
    grid_size = int(sqrt(len(links)))
    path_len = grid_size - 1
    result = find_by_distance(links, corner_poles[0], path_len)
    result = result & find_by_distance(links, corner_poles[1], path_len)
    result = result - set(corner_poles)  # required for example only
    # print(corner_poles)
    # print(result)

    return result.pop()


@dataclass
class Vector:
    x: int
    y: int

    def __add__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: 'Vector') -> 'Vector':
        return Vector(self.x - other.x, self.y - other.y)

    def __iter__(self):
        yield self.x
        yield self.y

    def __mul__(self, other: 'Vector') -> float:
        return self.x * other.x + self.y * other.y

    @property
    def length(self) -> float:
        return sqrt(self * self)

    def rotate(self, angle: float) -> 'Vector':
        return Vector(self.x * cos(angle) - self.y * sin(angle), self.x * sin(angle) + self.y * cos(angle))


ZeroVector = Vector(0, 0)


def part_2(input: str, target_coords: dict[str, Vector], is_example: bool = False):
    links = parse_links(input)
    corners = set[str]()
    edges = set[str]()
    for pole, connected_poles in links.items():
        if len(connected_poles) == 2:
            corners.add(pole)
        if len(connected_poles) == 3:
            edges.add(pole)

    # unfold grid - set coordinates for each pole
    dim = int(sqrt(len(links)))
    start = min(corners)
    v1, v2 = sorted(links[start], reverse=True)  # selected order to avoid flipping
    coordinates = {
        start: Vector(0, 0),
        v1: Vector(1, 0),
        v2: Vector(0, 1),
    }
    round = (links[v1] | links[v2]) - coordinates.keys()
    while round:
        to_check = deque(round)
        while to_check:
            pole = to_check.popleft()
            pole_coords = None
            if len(links[pole]) == 3:
                neighbour_edge = next((coordinates[p] for p in links[pole] if p in coordinates and p in edges), None)
                if neighbour_edge:
                    x, y = neighbour_edge
                    if x == 0 or x == dim - 1:
                        pole_coords = (x, y + 1)
                    else:
                        pole_coords = (x + 1, y)
                else:
                    neighbour_corner = next(coordinates[p] for p in links[pole] if p in coordinates and p in corners)
                    x, y = neighbour_corner
                    if x == 0:
                        pole_coords = (x + 1, y)
                    else:
                        pole_coords = (x, y + 1)
            elif len(links[pole]) == 2:
                filled_edges = [e for e in links[pole] if e in coordinates]
                if len(filled_edges) == 1:
                    x, y = coordinates[filled_edges[0]]
                    pole_coords = (0, dim - 1) if x == 0 else (dim - 1, 0)
                else:
                    pole_coords = (dim - 1, dim - 1)
            else:
                filled_neigbours = [p for p in links[pole] if p in coordinates]
                # neighbours are not processed, push to the end of queue
                assert len(filled_neigbours) == 2, filled_neigbours
                x1, y1 = coordinates[filled_neigbours[0]]
                x2, y2 = coordinates[filled_neigbours[1]]
                pole_coords = (max(x1, x2), max(y1, y2))

            assert pole_coords, 'Missed some branch'
            coordinates[pole] = Vector(*pole_coords)

        round = {c for p in round for c in links[p]} - coordinates.keys()

    shift = target_coords['1']

    vector_source = coordinates['2'] - coordinates['1']
    vector_target = target_coords['2'] - target_coords['1']
    rotation_angle = -acos(vector_source * vector_target / vector_source.length / vector_target.length)

    result = (coordinates['1'] - coordinates['1']).rotate(rotation_angle) + shift
    print(result, result == target_coords['1'])
    result = (coordinates['2'] - coordinates['1']).rotate(rotation_angle) + shift
    print(result, result == target_coords['2'])
    result = (coordinates['3'] - coordinates['1']).rotate(rotation_angle) + shift
    print(result, result == target_coords['3'])

    if not is_example:
        result = (coordinates['2026'] - coordinates['1']).rotate(rotation_angle) + shift

    return result


if __name__ == '__main__':
    puzzle = get_puzzle(year=2026, day=6)
    example_grid = puzzle.examples[0].input_data
    print('Ex result', part_1(example_grid))
    print('Solution part 1:', part_1(input=puzzle.input_data))

    print('---')

    print(
        'Ex result',
        part_2(
            input=example_grid,
            target_coords={
                '1': Vector(11, 20),
                '2': Vector(10, 22),
                '3': Vector(12, 20),
            },
            is_example=True,
        ),
    )
    print(
        'Solution part 2:',
        part_2(
            input=puzzle.input_data,
            target_coords={
                '1': Vector(47, 30),
                '2': Vector(29, 59),
                '3': Vector(56, 35),
            },
        ),
    )
