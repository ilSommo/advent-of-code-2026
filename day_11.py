"""Day 11: Sprawling Warehouse."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"


import operator

COMPARISONS = {"<": operator.lt, ">": operator.gt}
INPUT = 2026


def part_1(puzzle_input):
    """Solve first part."""
    acc = INPUT

    for kind, x, op, y in parse_input(puzzle_input):
        if op is None or COMPARISONS[op](acc, y):
            acc = acc + x if kind == "+" else x - acc

    return acc


def part_2(puzzle_input):
    """Solve second part."""
    # Run the program backwards from INPUT, keeping the starting values
    # as ranges: undoing an operation moves a range, and a condition
    # cuts it in two so the ranges stay few
    ranges = [(INPUT, INPUT)]

    for kind, x, op, y in reversed(parse_input(puzzle_input)):
        new_ranges = []

        for lo, hi in ranges:
            # Flipping reverses the order of the bounds
            undone = (lo - x, hi - x) if kind == "+" else (x - hi, x - lo)

            if op is None:
                new_ranges.append(undone)
            else:
                # Either the line ran, so the condition held before it,
                # or it was skipped, so the value didn't change
                applied, _ = split(undone, op, y)
                _, skipped = split((lo, hi), op, y)
                new_ranges += [r for r in (applied, skipped) if r]

        ranges = merge(new_ranges)

    return sum(hi - lo + 1 for lo, hi in ranges)


def merge(ranges):
    """Sort ranges and join those that overlap or touch."""
    merged = []

    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], hi)
        else:
            merged.append([lo, hi])

    return merged


def parse_input(puzzle_input):
    """Return each line as (kind, x, op or None, y or None)."""
    instructions = []

    for line in puzzle_input.splitlines():
        tokens = line.split()

        if tokens[3] == "+":
            kind, x = "+", int(tokens[4])
        else:
            kind, x = "-", int(tokens[2])

        op, y = (tokens[7], int(tokens[8])) if "if" in tokens else (None, None)
        instructions.append((kind, x, op, y))

    return instructions


def split(bounds, op, y):
    """Split range into parts where the condition holds and fails."""
    lo, hi = bounds

    if op == "<":
        holding, failing = (lo, min(hi, y - 1)), (max(lo, y), hi)
    else:
        holding, failing = (max(lo, y + 1), hi), (lo, min(hi, y))

    return (
        holding if holding[0] <= holding[1] else None,
        failing if failing[0] <= failing[1] else None,
    )
