"""Day 5: Rhythmic Factory."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"

import math
import re

LIMIT = 10_000


def part_1(puzzle_input):
    """Solve first part."""
    return sum(compute_reachable(parse_buttons(puzzle_input), max_presses=3))


def part_2(puzzle_input):
    """Solve second part."""
    return sum(compute_reachable(parse_buttons(puzzle_input)))


def parse_buttons(puzzle_input):
    """Parse input and return set of buttons."""
    return frozenset(re.findall(r"\[(.+?)\]", puzzle_input))


def press(button, state):
    """Press a button and apply it to a state."""
    if button == "oct":
        new_state = int(format(state, "o"))
    elif button == "bksp":
        new_state = state // 10
    elif "->" in button:
        a, b = button.split("->")
        new_state = int(str(state).replace(a, b))
    elif button[0] == "*":
        new_state = state * int(button[1:])
    elif button[0] == "/":
        new_state = state // int(button[1:])
    else:
        new_state = int(str(state) + button)

    return new_state if new_state < LIMIT else state


def compute_reachable(buttons, max_presses=math.inf):
    """Compute the reachable states after max_presses presses."""
    reachable = {0}
    current = {0}
    presses = 0

    while current and presses < max_presses:
        current = {
            press(button, state) for button in buttons for state in current
        }
        current -= reachable  # Ignore already visited states
        reachable |= current
        presses += 1

    return reachable
