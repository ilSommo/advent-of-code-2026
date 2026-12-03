"""Advent of Code 2026"""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"


import importlib
from argparse import ArgumentParser
from pathlib import Path


def main():
    """Parse arguments and print the answers."""
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "day", type=int, nargs="?", help="puzzle day; omit to run every day"
    )
    parser.add_argument("-p", "--part", type=int, choices=(1, 2), help="part to solve")
    parser.add_argument(
        "-e", "--examples", action="store_true", help="only run examples"
    )
    args = parser.parse_args()

    if args.day is None and args.examples:
        parser.error("--examples requires a day")

    runs = find_runs(args.day, args.examples)
    parts = (args.part,) if args.part else (1, 2)
    rows = [[""] + [f"Part {part}" for part in parts]]

    for label, day, path in runs:
        module = importlib.import_module(f"day_{day}")
        puzzle_input = path.read_text(encoding="ascii").rstrip("\n")
        row = [label]

        for part in parts:
            solve = getattr(module, f"part_{part}", None)
            row.append(str(solve(puzzle_input)) if solve else "-")

        rows.append(row)

    print_table(rows)


def find_runs(day, examples_only):
    """List the runs to solve."""
    runs = []

    if day is None:
        days = sorted(
            int(path.stem.removeprefix("day_")) for path in Path().glob("day_*.py")
        )

        for each_day in days:
            path = Path(f"inputs/day-{each_day}.txt")

            if path.exists():
                runs.append((f"Day {each_day}", each_day, path))

        return runs

    for path in sorted(
        Path(f"examples/day-{day}").glob("*.txt"), key=lambda path: int(path.stem)
    ):
        runs.append((f"Example {path.stem}", day, path))

    if not examples_only:
        runs.append(("Input", day, Path(f"inputs/day-{day}.txt")))

    return runs


def print_table(rows):
    """Print a table with the first column left-aligned and the rest right-aligned."""
    widths = [max(len(cell) for cell in column) for column in zip(*rows)]

    for row in rows:
        cells = [row[0].ljust(widths[0])]
        cells += [cell.rjust(width) for cell, width in zip(row[1:], widths[1:])]
        print("  ".join(cells).rstrip())


if __name__ == "__main__":
    main()
