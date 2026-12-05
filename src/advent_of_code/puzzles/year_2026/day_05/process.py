import re
from collections import deque
from collections.abc import Callable
from functools import partial
from typing import Literal

from advent_of_code.common import read_file, timed_run

START = 0
DISPLAY_MAX = 9999

BUTTON_PATTERN = r"\[(.+?)\]"


def append(display: int, operand: int) -> int:
    return display * 10 + operand


def mul(display: int, operand: int) -> int:
    return display * operand


def floor_div(display: int, operand: int) -> int:
    return display // operand


def replace(display: int, operand_1: int, operand_2: int) -> int:
    return int(str(display).replace(str(operand_1), str(operand_2)))


def oct_fn(display: int) -> int:
    return int(f"{display:o}")


def bksp(display: int) -> int:
    return display // 10


def parse(raw_buttons: str) -> list[Callable[[int], int]]:
    buttons = []
    for raw_btn_match in re.finditer(BUTTON_PATTERN, raw_buttons):
        raw_btn = raw_btn_match[1]
        if raw_btn == "oct":
            buttons.append(oct_fn)
        elif raw_btn == "bksp":
            buttons.append(bksp)
        elif len(raw_btn) == 1:
            # append
            buttons.append(partial(append, operand=int(raw_btn)))
        elif len(raw_btn) == 2:
            if raw_btn[0] == "*":
                # mul
                buttons.append(partial(mul, operand=int(raw_btn[1])))
            elif raw_btn[0] == "/":
                # floor div
                buttons.append(partial(floor_div, operand=int(raw_btn[1])))
            else:
                raise ValueError
        elif len(raw_btn) == 4:
            # replace
            buttons.append(
                partial(replace, operand_1=int(raw_btn[0]), operand_2=int(raw_btn[3]))
            )
        else:
            raise ValueError
    return buttons


def press(
    buttons: list[Callable[[int], int]], mode: Literal["part_1", "part_2"]
) -> int:
    unique = {START}
    q = deque([(START, 1)])

    while q:
        display, depth = q.pop()
        if mode == "part_1" and depth > 3:
            break
        for btn in buttons:
            result = btn(display)
            if result in unique or (mode == "part_2" and result > DISPLAY_MAX):
                continue
            unique.add(result)
            q.appendleft((result, depth + 1))
    return sum(unique)


def run():
    raw_buttons = read_file()
    buttons = parse(raw_buttons)
    print(press(buttons, "part_1"))
    print(press(buttons, "part_2"))


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
