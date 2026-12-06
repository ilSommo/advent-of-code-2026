"""Day 6: Obscured Airfield."""

__author__ = "Martino M. L. Pulici <martino.pulici@proton.me>"
__date__ = "2026"
__license__ = "MIT"


import collections
import itertools

ANCHORS = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
CORNER_EDGES = 2
EXAMPLE_ANCHORS = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
EXAMPLE_TARGET = "7"
TARGET = "2026"


def part_1(puzzle_input):
    """Solve first part."""
    connections = parse_connections(puzzle_input)

    distances = compute_distances(connections, get_corners(connections))

    # The middle of the grid is the light farthest from every corner
    return max(distances, key=distances.__getitem__)


def part_2(puzzle_input, example=False):
    """Solve second part."""
    anchors = EXAMPLE_ANCHORS if example else ANCHORS
    target = EXAMPLE_TARGET if example else TARGET

    coordinates = grid_coordinates(parse_connections(puzzle_input))
    x, y = place(target, coordinates, anchors)

    return f"{x},{y}"


def compute_distances(connections, starts):
    """Compute the distance of every light from the nearest start."""
    current_lights = set(starts)
    distances = {}
    distance = 0

    while current_lights:
        for light in current_lights:
            distances[light] = distance

        new_lights = {
            neighbor
            for light in current_lights
            for neighbor in connections[light]
        }
        current_lights = new_lights - distances.keys()

        distance += 1

    return distances


def get_corners(connections):
    """Return corners."""
    return {k for k, v in connections.items() if len(v) == CORNER_EDGES}


def grid_coordinates(connections):
    """Assign grid coordinates to every light."""
    origin, *others = get_corners(connections)

    distances_from_origin = compute_distances(connections, {origin})

    # The farthest corner is opposite origin; the other two share a side
    # with it
    opposite = max(others, key=distances_from_origin.__getitem__)
    side_corner = next(corner for corner in others if corner != opposite)

    distances_from_side = compute_distances(connections, {side_corner})
    side = distances_from_origin[side_corner]

    coordinates = {}

    # With origin at (0, 0) and side_corner at (side, 0), a light at
    # (x, y) is (x + y) wires from origin and (side - x + y) wires from
    # side_corner
    for light in connections:
        d_origin, d_side = (
            distances_from_origin[light],
            distances_from_side[light],
        )
        coordinates[light] = (
            (d_origin - d_side + side) // 2,
            (d_origin + d_side - side) // 2,
        )

    return coordinates


def parse_connections(puzzle_input):
    """Return a graph of the connections."""
    connections = collections.defaultdict(set)

    for line in puzzle_input.splitlines():
        a, bs = line.split("-")

        for b in bs.split(","):
            connections[a].add(b)
            connections[b].add(a)

    return frozendict({k: frozenset(v) for k, v in connections.items()})  # pyright: ignore[reportCallIssue]


def place(target, coordinates, anchors):
    """Find where target lands with the grid oriented to the anchors."""
    first = next(iter(anchors))

    # Try the 8 orientations of a square (each axis flipped or not,
    # swapped or not)
    for orientation in itertools.product((False, True), repeat=3):
        # The first anchor fixes the shift
        first_x, first_y = rotate(coordinates[first], *orientation)
        dx, dy = anchors[first][0] - first_x, anchors[first][1] - first_y

        if all(
            rotate(coordinates[light], *orientation) == (x - dx, y - dy)
            for light, (x, y) in anchors.items()
        ):
            target_x, target_y = rotate(coordinates[target], *orientation)
            return target_x + dx, target_y + dy

    raise ValueError("No orientation fits the anchors")


def rotate(position, flip_x, flip_y, switch):
    """Flip and swap the axes of a position."""
    x, y = position
    x, y = -x if flip_x else x, -y if flip_y else y

    return (y, x) if switch else (x, y)
