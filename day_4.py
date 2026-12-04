"""Day 4: Perilous Pier"""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"


def part_1(puzzle_input):
    """Solve first part."""
    return sum(required_instructions(barcode) for barcode in puzzle_input.splitlines())


def part_2(puzzle_input):
    """Solve second part."""
    return required_instructions(puzzle_input.replace("\n", ""))


def required_instructions(barcode):
    """Compute the minimum number of instructions required to print a barcode."""
    for period in range(1, len(barcode)):
        if is_repetition(barcode, period):
            return period

    return len(barcode)


def is_repetition(barcode, period):
    """Check if barcode repeats with given period, with '?' matching any color."""
    for offset in range(period):
        colors = set(barcode[offset::period])  # Colors that must be equal

        if len(colors - {"?"}) > 1:  # Check if colors are equal, ignoring '?'s
            return False

    return True
