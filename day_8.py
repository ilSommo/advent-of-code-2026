"""Day 8: Word Pass."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import math

OFFSET_2 = 100_000_000_000_000


def part_1(puzzle_input):
    """Solve first part."""
    seed, start, length = parse_input(puzzle_input)

    return password(seed, start, length)


def part_2(puzzle_input):
    """Solve second part."""
    seed, start, length = parse_input(puzzle_input)

    return password(seed, start + OFFSET_2, length)


def get_letter(position, seed):
    """Get the letter at a 0-based position."""
    if position < len(seed):
        return seed[position]

    # Step k appends k letters, so (k * (k + 1) / 2) letters follow the
    # seed after k steps; position belongs to the first step reaching it
    extra = position - len(seed)
    step = (math.isqrt(8 * extra + 1) - 1) // 2 + 1
    offset = extra - (step * (step - 1)) // 2

    # The step copies the step letters from index (step - 1) in reverse
    return get_letter(2 * step - 2 - offset, seed)


def parse_input(puzzle_input):
    """Return seed, password start, and password length."""
    lines = puzzle_input.splitlines()
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    length = int(lines[2].split()[-1])

    return seed, start, length


def password(seed, start, length):
    """Read the password; start counts from 1."""
    return "".join(
        get_letter(position, seed)
        for position in range(start - 1, start - 1 + length)
    )
