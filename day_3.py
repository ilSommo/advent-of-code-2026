"""Day 3: Foggy Forest."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import itertools


def part_1(puzzle_input):
    """Solve first part."""
    return count_squares(get_trees(puzzle_input), axis_aligned=True)


def part_2(puzzle_input):
    """Solve second part."""
    return count_squares(get_trees(puzzle_input), axis_aligned=False)


def count_squares(trees, axis_aligned):
    """Count squares with a tree on every corner."""
    squares = 0

    for (row_0, col_0), (row_1, col_1) in itertools.combinations(
        sorted(trees), 2
    ):
        d_row, d_col = row_1 - row_0, col_1 - col_0

        # Axis-aligned squares have only horizontal and vertical edges
        if axis_aligned and d_row and d_col:
            continue

        # Rotate the edge by 90 degrees, either way, to find the other
        # corners
        for sign in (1, -1):
            corner_0 = (row_0 - sign * d_col, col_0 + sign * d_row)
            corner_1 = (row_1 - sign * d_col, col_1 + sign * d_row)

            # Count each square once from its first two corners in
            # reading order; corner_1 always follows corner_0, so
            # checking corner_0 suffices
            if corner_0 > (row_1, col_1) and {corner_0, corner_1} <= trees:
                squares += 1

    return squares


def get_trees(puzzle_input):
    """Get set of tree coordinates."""
    return frozenset(
        (row, col)
        for row, line in enumerate(puzzle_input.splitlines())
        for col, char in enumerate(line)
        if char == "#"
    )
