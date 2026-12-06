"""Day 2: Fulminating Farmland."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import itertools

PATTERN = "roygbv"
# Greedy order: backwards around the wheel from START
SORTING_PATTERN = "rvbgyo"
START = "r"


def part_1(puzzle_input):
    """Solve first part."""
    return total_distance(puzzle_input)


def part_2(puzzle_input):
    """Solve second part."""
    return total_distance(
        "".join(sorted(puzzle_input, key=SORTING_PATTERN.index))
    )


def distance(old, new):
    """Compute distance from old to new."""
    return (PATTERN.index(new) - PATTERN.index(old)) % len(PATTERN) or len(
        PATTERN
    )


def total_distance(program):
    """Compute total distance of a program."""
    return sum(
        distance(old, new) for old, new in itertools.pairwise(START + program)
    )
