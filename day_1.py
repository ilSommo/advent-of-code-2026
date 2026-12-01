"""Day 1: Dusty Shed"""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

from collections import Counter
from math import prod


def part_1(puzzle_input):
    """Solve first part."""
    return prod(
        int(element[0]) for element in Counter(puzzle_input.split("\n")).most_common(3)
    )


def part_2(puzzle_input):
    """Solve second part."""
    return prod(
        int(element[0])
        for element in Counter(puzzle_input.split("\n")).most_common()[-3:]
    )
