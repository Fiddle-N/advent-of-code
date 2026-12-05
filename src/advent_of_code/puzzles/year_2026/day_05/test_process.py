from advent_of_code.puzzles.year_2026.day_05 import process


def test_button_pressing_part_1() -> None:
    raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    buttons = process.parse(raw_buttons)
    assert process.press(buttons, "part_1") == 4268


def test_button_pressing_part_2() -> None:
    raw_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    buttons = process.parse(raw_buttons)
    assert process.press(buttons, "part_2") == 35332647
