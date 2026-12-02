import pytest

from advent_of_code.puzzles.year_2026.day_02 import process


@pytest.mark.parametrize(
    "waypoints,distance",
    [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ],
)
def test_traverse(waypoints: str, distance: int) -> None:
    program_waypoints = process.parse(waypoints)
    assert process.traverse(program_waypoints) == distance


@pytest.mark.parametrize(
    "waypoints,distance",
    [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ],
)
def test_optimised_traverse(waypoints: str, distance: int) -> None:
    program_waypoints = process.parse(waypoints)
    assert process.optimised_traverse(program_waypoints) == distance
