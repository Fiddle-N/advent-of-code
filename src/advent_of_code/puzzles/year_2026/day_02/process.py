from enum import Enum
from itertools import pairwise, chain
from collections import Counter

from advent_of_code.common import read_file, timed_run


class Waypoint(Enum):
    RED = "r"
    ORANGE = "o"
    YELLOW = "y"
    GREEN = "g"
    BLUE = "b"
    VIOLET = "v"


WAYPOINT_ORDER = [
    Waypoint.RED,
    Waypoint.ORANGE,
    Waypoint.YELLOW,
    Waypoint.GREEN,
    Waypoint.BLUE,
    Waypoint.VIOLET,
]

OPTIMISED_ORDER = [WAYPOINT_ORDER[0]] + list(reversed(WAYPOINT_ORDER[1:]))

START = Waypoint.RED


def parse(input_: str) -> list[Waypoint]:
    return [Waypoint(w) for w in input_]


def distance_to(
    from_waypoint: Waypoint,
    to_waypoint: Waypoint,
) -> int:
    from_pos = WAYPOINT_ORDER.index(from_waypoint)
    to_pos = WAYPOINT_ORDER.index(to_waypoint)
    if to_pos <= from_pos:
        return len(WAYPOINT_ORDER) - (from_pos - to_pos)
    else:
        return to_pos - from_pos


def traverse(program: list[Waypoint]):
    return sum(
        distance_to(from_, to) for from_, to in pairwise(chain([START], program))
    )


def optimised_traverse(program: list[Waypoint]) -> int:
    count = Counter(program)
    total = 0
    from_ = START
    for to in OPTIMISED_ORDER:
        if count[to] == 0:
            continue
        total += distance_to(from_, to) + len(WAYPOINT_ORDER) * (count[to] - 1)
        from_ = to
    return total


def run():
    waypoints = read_file()
    program_waypoints = parse(waypoints)
    print(traverse(program_waypoints))
    print(optimised_traverse(program_waypoints))


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
