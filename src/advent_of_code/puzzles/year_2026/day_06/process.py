from collections import defaultdict, deque
from dataclasses import dataclass

from advent_of_code.common import read_file, timed_run, Coords

CORNER_NEIGHBOURS = 2
EDGE_NEIGHBOURS = 3


@dataclass
class OrientationParams:
    given: dict[int, Coords]
    requested: int


def parse(raw_points: str) -> dict[int, set[int]]:
    points = defaultdict(set)
    for raw_connection in raw_points.splitlines():
        source, raw_targets = raw_connection.split("-")
        targets = raw_targets.split(",")
        for target in targets:
            points[int(source)].add(int(target))
            points[int(target)].add(int(source))
    return points


class PointResolver:
    def __init__(self, points: dict[int, set[int]]):
        self._points = points

    def _resolve_corners(self) -> set[int]:
        return {source for source, targets in self._points.items() if len(targets) == 2}

    def _resolve_edge(
        self, corners: set[int], corner: int, neighbour: int
    ) -> list[int]:
        edge = [corner, neighbour]
        prev_point = corner
        while True:
            if neighbour in corners:
                # end of edge
                return edge
            next_points = self._points[neighbour] - {prev_point}
            next_edge_point = []
            for point in next_points:
                if len(self._points[point]) in (CORNER_NEIGHBOURS, EDGE_NEIGHBOURS):
                    next_edge_point.append(point)
            assert len(next_edge_point) == 1
            (next_edge_point,) = next_edge_point
            edge.append(next_edge_point)
            prev_point = neighbour
            neighbour = next_edge_point

    def _resolve_grid(self, orig_edges: list[list[int]]) -> dict[int, Coords]:
        # fully resolve grid
        grid_lookup = {}

        ## fully resolve top and left edges
        orig_edge_x, orig_edge_y = orig_edges
        for idx, point in enumerate(orig_edge_x):
            grid_lookup[point] = Coords(0, idx)
        for idx, point in enumerate(orig_edge_y):
            grid_lookup[point] = Coords(idx, 0)

        ## fully resolve rest of grid
        q = deque(self._points.keys() - grid_lookup.keys())

        while q:
            point = q.popleft()
            neighbours = self._points[point]
            seen_neighbours = neighbours & grid_lookup.keys()
            if len(seen_neighbours) == 2:
                seen_0, seen_1 = list(seen_neighbours)
                seen_0_coord = grid_lookup[seen_0]
                seen_1_coord = grid_lookup[seen_1]
                grid_lookup[point] = Coords(
                    max(seen_0_coord.x, seen_1_coord.x),
                    max(seen_0_coord.y, seen_1_coord.y),
                )
            else:
                q.append(point)

        return grid_lookup

    def _rotate_and_check(
        self,
        resolved_coords: list[Coords],
        oriented_coords: list[Coords],
        max_axis_val: int,
    ) -> Coords | None:
        for _ in range(4):
            # rotate
            resolved_coords = [
                Coords(max_axis_val - coords.y, coords.x) for coords in resolved_coords
            ]
            offsets = [
                coord_b - coord_a
                for coord_a, coord_b in zip(resolved_coords, oriented_coords)
            ]  # intentionally skip last resolved coord
            if len(set(offsets)) == 1:
                offset = offsets[0]
                located_coords = resolved_coords[-1] + offset
                return located_coords
        return None

    def _resolve_orientation(
        self,
        orientation_params: OrientationParams,
        grid_lookup: dict[int, Coords],
        max_axis_val: int,
    ) -> Coords:
        resolved_coords = [grid_lookup[point] for point in orientation_params.given] + [
            grid_lookup[orientation_params.requested]
        ]
        oriented_coords = list(orientation_params.given.values())
        located_coords = self._rotate_and_check(
            resolved_coords, oriented_coords, max_axis_val
        )
        if located_coords:
            return located_coords

        # flip
        resolved_coords = [
            Coords(max_axis_val - coords.x, coords.y) for coords in resolved_coords
        ]
        located_coords = self._rotate_and_check(
            resolved_coords, oriented_coords, max_axis_val
        )
        if located_coords:
            return located_coords

        raise ValueError

    def resolve(
        self, orientation_params: OrientationParams | None = None
    ) -> tuple[int, str | None]:
        corners = self._resolve_corners()
        assert len(corners) == 4

        # resolve edges
        origin = next(iter(corners))  # choose randomly
        orig_edges = [
            self._resolve_edge(corners, origin, adj_point)
            for adj_point in self._points[origin]
        ]
        length = len(orig_edges[0])
        max_axis_val = length - 1

        grid_lookup = self._resolve_grid(orig_edges)

        grid = {coord: point for point, coord in grid_lookup.items()}

        dist_to_centre = length // 2
        middle_point = grid[Coords(dist_to_centre, dist_to_centre)]

        if orientation_params is None:
            return middle_point, None

        located_coords = self._resolve_orientation(
            orientation_params, grid_lookup, max_axis_val
        )
        return middle_point, f"{located_coords.x},{located_coords.y}"


def run():
    raw_points = read_file()
    points = parse(raw_points)
    print(
        PointResolver(points).resolve(
            orientation_params=OrientationParams(
                given={1: Coords(47, 30), 2: Coords(29, 59), 3: Coords(56, 35)},
                requested=2026,
            )
        )
    )


def main() -> None:
    timed_run(run)


if __name__ == "__main__":
    main()
