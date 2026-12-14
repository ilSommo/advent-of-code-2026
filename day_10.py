"""Day 10: Icy Expanse."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"


import collections
import heapq
import itertools
import math

DIRECTIONS = (-1, 1, 1j, -1j)
Region = collections.namedtuple(
    "Region", ("robots", "shelters", "moves", "distances")
)


def part_1(puzzle_input):
    """Solve first part."""
    return math.prod(
        sum(fewest_instructions({robot}, region) for robot in region.robots)
        for region in parse_input(puzzle_input)
    )


def part_2(puzzle_input):
    """Solve second part."""
    return math.prod(
        fewest_instructions(region.robots, region)
        for region in parse_input(puzzle_input)
    )


def estimate(positions, region):
    """Return the fewest instructions any state could still need."""
    return max(region.distances[position] for position in positions)


def fewest_instructions(robots, region):
    """Find the fewest instructions to shelter robots with A*."""
    start = frozenset(robots)
    counter = itertools.count()  # Break ties, as frozensets can't be compared
    visited = set()
    heap = [(estimate(start, region), next(counter), start, 0)]

    while heap:
        _, _, positions, instructions = heapq.heappop(heap)

        if positions <= region.shelters:
            return instructions

        if positions in visited:
            continue

        visited.add(positions)

        for direction in DIRECTIONS:
            new_positions = frozenset(
                region.moves[position, direction] for position in positions
            )

            if new_positions not in visited:
                heapq.heappush(
                    heap,
                    (
                        instructions + 1 + estimate(new_positions, region),
                        next(counter),
                        new_positions,
                        instructions + 1,
                    ),
                )

    raise ValueError("The robots can never all reach a shelter")


def parse_input(puzzle_input):
    """Return the regions, with precomputed moves and distances."""
    return [parse_region(block) for block in puzzle_input.split("\n\n")]


def parse_region(block):
    """Parse a region and precompute goals and distances."""
    tiles = {
        i + j * 1j: char
        for i, line in enumerate(block.splitlines())
        for j, char in enumerate(line)
        if char != "#"
    }
    robots = frozenset(p for p, char in tiles.items() if char == "@")
    shelters = frozenset(p for p, char in tiles.items() if char == "S")

    # Where a robot ends up after each instruction
    moves = {
        (position, direction): (
            position + direction if position + direction in tiles else position
        )
        for position in tiles
        for direction in DIRECTIONS
    }

    return Region(robots, shelters, moves, shelter_distances(tiles, shelters))


def shelter_distances(tiles, shelters):
    """Return each tile's steps to the nearest shelter with BFS."""
    distances = dict.fromkeys(shelters, 0)
    queue = collections.deque(shelters)

    while queue:
        position = queue.popleft()

        for direction in DIRECTIONS:
            neighbour = position + direction

            if neighbour in tiles and neighbour not in distances:
                distances[neighbour] = distances[position] + 1
                queue.append(neighbour)

    return distances
