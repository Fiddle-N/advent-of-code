from dataclasses import dataclass
from itertools import combinations

from advent_of_code.common import read_file, timed_run, Coords


@dataclass
class Forest:
    trees: set[Coords]
    ordered: list[Coords]
    rows: list[list[Coords]]


def parse(forest_str: str) -> Forest:
    trees = set()
    ordered = []
    rows = []

    for y, raw_row in enumerate(forest_str.splitlines()):
        row = []
        for x, space in enumerate(raw_row):
            if space != "#":
                continue
            tree = Coords(x, y)
            trees.add(tree)
            ordered.append(tree)
            row.append(tree)
        rows.append(row)

    return Forest(trees, ordered, rows)


def count_all_squares(forest: Forest) -> tuple[int, int]:
    aligned_total = 0
    total = 0
    seen = set()
    for tree_0, tree_1 in combinations(forest.ordered, 2):
        dist = tree_1 - tree_0
        candidate_0 = Coords(tree_0.x - dist.y, tree_0.y + dist.x)
        candidate_1 = Coords(tree_1.x - dist.y, tree_1.y + dist.x)
        if candidate_0 not in forest.trees:
            continue
        if candidate_1 not in forest.trees:
            continue
        square = frozenset([tree_0, tree_1, candidate_0, candidate_1])
        if square in seen:
            continue
        seen.add(square)
        total += 1
        if dist.y == 0:
            aligned_total += 1
    return aligned_total, total


def run():
    forest_str = read_file()
    forest = parse(forest_str)
    print(count_all_squares(forest))


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
