"""Day 1: Dusty Shed."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import math
from collections import Counter


def part_1(puzzle_input):
    """Solve first part."""
    return math.prod(rank_ids(puzzle_input)[:3])


def part_2(puzzle_input):
    """Solve second part."""
    return math.prod(rank_ids(puzzle_input)[-3:])


def rank_ids(puzzle_input):
    """Return IDs ordered from most to least common."""
    counter = Counter(map(int, puzzle_input.splitlines()))

    # The puzzle guarantees no tied counts, so most_common's order is
    # well defined
    return tuple(id_ for id_, _ in counter.most_common())
