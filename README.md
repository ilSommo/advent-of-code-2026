# Advent of Code 2026

Solutions to the puzzles of [Advent of Code 2026](https://adventofcode.com/2026) in Python.

## Usage

The solutions use only the standard library, so no installation is needed; any Python matching the version in `.python-version` will do.

```
python main.py               # every day, puzzle inputs only
python main.py DAY           # a specific day, examples and puzzle input
python main.py DAY -e        # a specific day, examples only
python main.py DAY -p {1,2}  # a specific day, only one part
```

Results are printed as a table, one row per example or input, with the time each row took.
When the expected answer is known, ✓ marks a right answer and ✗ a wrong one, followed by the expected answer.
Examples only run for the parts whose answer is known.

## Layout

```
day_N.py              solutions, exposing part_1 and part_2
examples/day-N/*.in   examples, one numbered file each (1.in, 2.in, ...)
examples/day-N/*.ans  expected answers of the examples
inputs/day-N.in       puzzle inputs (not committed)
inputs/day-N.ans      accepted answers (not committed)
main.py               runner
```

## Answers

Each `.ans` file holds the expected answers for the `.in` file with the same name, one line per part; a `-` marks a part the file does not apply to.
For puzzle inputs the file is optional, and answers without one are printed unchecked.

## Inputs

Puzzle inputs are personal and are not included, as the [Advent of Code FAQ](https://adventofcode.com/2026/about) asks.
To run a day, download your input from the puzzle page and save it as `inputs/day-N.in`.

## License

The code is released under the MIT License.
Puzzles and inputs belong to Advent of Code, created by Eric Wastl.
