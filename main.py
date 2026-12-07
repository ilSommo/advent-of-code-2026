"""Advent of Code 2026."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import importlib
import inspect
import os
import time
from argparse import ArgumentParser
from pathlib import Path


def main():
    """Parse arguments and print the answers."""
    # Data paths are relative to the repo
    os.chdir(Path(__file__).resolve().parent)
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "day", type=int, nargs="?", help="puzzle day; omit to run every day"
    )
    parser.add_argument(
        "-p", "--part", type=int, choices=(1, 2), help="part to solve"
    )
    parser.add_argument(
        "-e", "--examples", action="store_true", help="only run examples"
    )
    args = parser.parse_args()

    if args.day is None and args.examples:
        parser.error("--examples requires a day")

    if args.day is not None and not Path(f"day_{args.day}.py").exists():
        parser.error(f"Day {args.day} has no solution file")

    parts = (args.part,) if args.part else (1, 2)
    rows = [[""] + [f"Part {part}" for part in parts] + ["Time"]]

    for label, day, path in find_runs(args.day, args.examples):
        row = solve_run(label, day, path, parts)

        if row is not None:
            rows.append(row)

    print_table(rows)


def solve_run(label, day, path, parts):
    """Solve one run and return its table row.

    Return None if there is nothing to run.
    """
    module = importlib.import_module(f"day_{day}")
    expected = read_answers(path)
    is_example = path.is_relative_to("examples")

    # Examples only run for the parts whose answer is known
    if is_example:
        parts_to_run = [part for part in parts if part in expected]
    else:
        parts_to_run = parts

    if not parts_to_run:
        return None

    puzzle_input = path.read_text(encoding="ascii").rstrip("\n")
    row = [label]
    start = time.perf_counter()

    for part in parts:
        solve = getattr(module, f"part_{part}", None)

        if part not in parts_to_run or solve is None:
            row.append("-")
            continue

        try:
            answer = call(solve, puzzle_input, is_example)
        except Exception as error:
            error.add_note(f"While solving {path}, part {part}")
            raise

        row.append(mark(answer, expected.get(part)))

    row.append(f"{(time.perf_counter() - start) * 1000:.1f} ms")

    return row


def call(solve, puzzle_input, is_example):
    """Call a solution, telling it whether the input is an example.

    The flag is only passed to solutions with an `example` parameter.
    """
    if "example" in inspect.signature(solve).parameters:
        return solve(puzzle_input, example=is_example)

    return solve(puzzle_input)


def find_runs(day, examples_only):
    """List the runs to solve."""
    runs = []

    if day is None:
        days = sorted(
            int(path.stem.removeprefix("day_"))
            for path in Path().glob("day_*.py")
        )

        for each_day in days:
            path = Path(f"inputs/day-{each_day}.in")

            if path.exists():
                runs.append((f"Day {each_day}", each_day, path))

        return runs

    for path in sorted(
        Path(f"examples/day-{day}").glob("*.in"),
        key=lambda path: int(path.stem),
    ):
        runs.append((f"Example {path.stem}", day, path))

    path = Path(f"inputs/day-{day}.in")

    if not examples_only and path.exists():
        runs.append(("Input", day, path))

    return runs


def read_answers(path):
    """Read the expected answers from the .ans file next to path."""
    answers_path = path.with_suffix(".ans")

    if not answers_path.exists():
        return {}

    lines = answers_path.read_text(encoding="ascii").splitlines()

    return {
        part: line for part, line in enumerate(lines, start=1) if line != "-"
    }


def mark(answer, expected):
    """Format an answer, marking it right or wrong."""
    if expected is None:
        return str(answer)

    if str(answer) == expected:
        return f"{answer} ✓"

    return f"{answer} ✗ ({expected})"


def print_table(rows):
    """Print a table with the results."""
    widths = [
        max(len(cell) for cell in column) for column in zip(*rows, strict=True)
    ]

    for row in rows:
        cells = [row[0].ljust(widths[0])]
        cells += [
            cell.rjust(width)
            for cell, width in zip(row[1:], widths[1:], strict=True)
        ]
        print("  ".join(cells).rstrip())


if __name__ == "__main__":
    main()
