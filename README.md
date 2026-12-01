# Advent of Code 2026

Solutions of puzzles from [Advent of Code 2026](https://adventofcode.com/2026) in Python.

## Usage

The solutions use only the standard library, so no installation is needed; any Python matching the version in `.python-version` will do.

```
python main.py               # every day, puzzle inputs only
python main.py DAY           # a specific day, examples and puzzle input
python main.py DAY -e        # a specific day, examples only
python main.py DAY -p {1,2}  # a specific day, only one part
```

Results are printed as a table, one row per example or input.

## Layout

```
day_N.py              solutions, exposing part_1 and part_2
examples/day-N/*.txt  examples, one file each
inputs/day-N.txt      puzzle inputs (not committed)
main.py               runner
```

## Inputs

Puzzle inputs are personal and are not included, as the [Advent of Code FAQ](https://adventofcode.com/2026/about) asks.
To run a day, download your input from the puzzle page and save it as `inputs/day-N.txt`.

## License

The code is released under the MIT License.
Puzzles and inputs belong to Advent of Code, created by Eric Wastl.
