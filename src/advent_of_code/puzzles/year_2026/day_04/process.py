from advent_of_code.common import read_file, timed_run

WILDCARD = "?"


def _check_code(code: str, seq: str) -> bool:
    for idx, char in enumerate(seq):
        positional_chars = code[idx :: len(seq)]
        positional_chars = positional_chars.replace(WILDCARD, "")
        unique_chars = set(positional_chars)
        if not (
            len(unique_chars) == 0
            or (len(unique_chars) == 1 and (char == WILDCARD or char in unique_chars))
        ):
            return False
    return True


def calculate_shortest_seq_len(code: str) -> int:
    for length in range(1, len(code) + 1):
        instrs = code[:length]
        is_valid = _check_code(code, instrs)
        if is_valid:
            return length
    raise Exception("unreachable")


def calculate_shortest_seq_lens(codes: str, remove_newlines: bool = False) -> int:
    if remove_newlines:
        codes = codes.replace("\n", "")
    return sum(calculate_shortest_seq_len(code) for code in codes.splitlines())


def run():
    codes = read_file()
    print(calculate_shortest_seq_lens(codes))
    print(calculate_shortest_seq_lens(codes, remove_newlines=True))


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
