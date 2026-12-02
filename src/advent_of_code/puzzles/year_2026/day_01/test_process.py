from advent_of_code.puzzles.year_2026.day_01 import process


def test_retrieve_common_ids() -> None:
    ids = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    assert process.retrieve_common_ids(ids) == (186276, 193050)
