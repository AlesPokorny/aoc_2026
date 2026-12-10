import heapq
import math
from collections import deque
from functools import lru_cache

from utils import load_input

DAY = 10


DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def parse_mazes(data: list[str]) -> list[tuple[tuple[str, ...], ...]]:
    mazes = []
    current = []

    for row in data:
        if row.strip() == "":
            if current:
                mazes.append(tuple(current))
                current = []
            continue

        current.append(tuple(row))

    if current:
        mazes.append(tuple(current))

    return mazes


@lru_cache
def bfs(maze: tuple[list[str], ...], start: tuple[int, int]) -> int:
    queue = deque([(start, 0)])
    seen = set()

    if maze[start[1]][start[0]] == "S":
        return 0

    while queue:
        (x, y), n_steps = queue.popleft()

        seen.add((x, y))

        for dx, dy in DIRECTIONS:
            # no need to check bounds, they can't run out
            new_x, new_y = x + dx, y + dy

            if (new_x, new_y) in seen:
                continue

            tile = maze[new_y][new_x]

            match tile:
                case "#":
                    continue
                case "S":
                    return n_steps + 1
                case _:
                    queue.append(((new_x, new_y), n_steps + 1))

    raise ValueError("No path found. Robot will not be safe")


def do(data: list[str]) -> int:
    mazes = parse_mazes(data)

    total_steps = []

    for maze in mazes:
        robot_coords = tuple((x, y) for y, row in enumerate(maze) for x, tile in enumerate(row) if tile == "@")

        n_steps = 0
        for robot_coord in robot_coords:
            n_steps += bfs(maze, robot_coord)

        total_steps.append(n_steps)

    return math.prod(total_steps)


def multi_robot_bfs(maze: list[list[str]], starts: list[tuple[int, int]]) -> int:
    queue = deque([(starts, 0)])
    seen = set()

    while queue:
        positions, n_moves = queue.popleft()

        seen.add(tuple(positions))

        for dx, dy in DIRECTIONS:
            new_positions = [(x + dx, y + dy) for x, y in positions]
            new_tiles = [maze[y][x] for x, y in new_positions]

            new_positions = [
                (nx, ny) if new_tiles[i] != "#" else (x, y)
                for i, ((nx, ny), (x, y)) in enumerate(zip(new_positions, positions))
            ]

            if tuple(new_positions) in seen:
                continue

            if all(maze[y][x] == "S" for x, y in new_positions):
                return n_moves + 1

            queue.append((new_positions, n_moves + 1))

    raise ValueError("Oops, I did it again")


def du_hast(data: list[str]) -> int:
    mazes = parse_mazes(data)

    total_steps = []

    for maze in mazes:
        robot_coords = tuple((x, y) for y, row in enumerate(maze) for x, tile in enumerate(row) if tile == "@")

        n_steps = a_star(maze, robot_coords)
        total_steps.append(n_steps)

    return math.prod(total_steps)


class Node:
    def __init__(self, coordinates: tuple[tuple[int, int], ...], g: int, h: int):
        self.coordinates = coordinates
        self.g = g
        self.h = h
        self.f = g + h

    def update_h(self, h: int):
        self.h = h
        self.f = self.g + h

    def are_robots_in_shelter(self, maze: list[list[str]]) -> bool:
        return all(maze[y][x] == "S" for x, y in self.coordinates)

    def __eq__(self, other):
        return self.coordinates == other.coordinates

    def __hash__(self) -> int:
        return hash(tuple(self.coordinates))

    def __lt__(self, other):
        return (self.f, self.g) < (other.f, other.g)


def calculate_heuristic(maze: list[list[str]], coordinates: list[tuple[int, int]]) -> int:
    return max(bfs(maze, coord) for coord in coordinates)


def a_star(maze: list[list[str]], start: tuple[tuple[int, int]]):
    start_node = Node(coordinates=start, g=0, h=calculate_heuristic(maze, start))
    open_list = [start_node]
    seen = set()

    while open_list:
        current_node = heapq.heappop(open_list)

        if current_node.coordinates in seen:
            continue

        if current_node.are_robots_in_shelter(maze):
            return current_node.g

        seen.add(current_node.coordinates)

        for dx, dy in DIRECTIONS:
            new_coordinates = tuple(
                (x + dx, y + dy) if maze[y + dy][x + dx] != "#" else (x, y) for x, y in current_node.coordinates
            )

            if new_coordinates in seen:
                continue

            new_node = Node(
                new_coordinates,
                g=current_node.g + 1,
                h=calculate_heuristic(maze, new_coordinates),
            )
            heapq.heappush(open_list, new_node)

    raise ValueError("Failed to shelter robots")


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return do(data)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return du_hast(data)
