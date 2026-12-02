"""Day 2: Fulminating Farmland"""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

from itertools import pairwise

PATTERN = "roygbv"
START = "r"


def part_1(puzzle_input):
    """Solve first part."""
    return total_distance(puzzle_input)


def part_2(puzzle_input):
    """Solve second part."""
    start_index = PATTERN.index(START)
    rotated = PATTERN[start_index:] + PATTERN[:start_index]
    sorting_pattern = START + rotated[:0:-1]

    return total_distance("".join(sorted(puzzle_input, key=sorting_pattern.index)))


def distance(old, new):
    """Compute distance from old to new."""
    return (PATTERN.index(new) - PATTERN.index(old)) % len(PATTERN) or len(PATTERN)


def total_distance(program):
    """Compute total distance of a program."""
    return sum(distance(old, new) for old, new in pairwise(START + program))
