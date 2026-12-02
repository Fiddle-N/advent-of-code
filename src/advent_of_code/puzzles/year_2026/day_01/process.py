from collections import Counter
from math import prod


from advent_of_code.common import read_file, timed_run


def retrieve_common_ids(ids: str) -> tuple[int, int]:
    id_count = Counter([int(id_) for id_ in ids.splitlines()])
    sorted_count = id_count.most_common()
    most_common = sorted_count[:3]
    least_common = sorted_count[-3:]
    return (
        prod([id_ for id_, _ in most_common]),
        prod([id_ for id_, _ in least_common]),
    )


def run():
    ids = read_file()
    print(retrieve_common_ids(ids))


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
