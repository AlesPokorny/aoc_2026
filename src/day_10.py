import heapq
import math
from collections import deque

from utils import load_input

DAY = 10


DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def parse_mazes(data: list[str]) -> list[list[list[str]]]:
    mazes = []
    current = []

    for row in data:
        if row.strip() == "":
            if current:
                mazes.append(current)
                current = []
            continue

        current.append(row)

    if current:
        mazes.append(current)

    return mazes


def bfs(maze: list[list[str]], start: tuple[int, int]) -> int:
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


def du_hast(data: list[str]) -> int:
    mazes = parse_mazes(data)

    total_steps = []

    for maze in mazes:
        robot_coords = tuple((x, y) for y, row in enumerate(maze) for x, tile in enumerate(row) if tile == "@")

        n_steps = a_star(maze, robot_coords)
        total_steps.append(n_steps)

    return math.prod(total_steps)


def calculate_heuristic(distances: dict[tuple[int, int], int], coordinates: tuple[tuple[int, int], ...]) -> int:
    return max(distances[coord] for coord in coordinates)


def precalculate_shelter_distances(maze: list[list[str]]) -> dict[tuple[int, int], int]:
    queue = deque((x, y) for y, row in enumerate(maze) for x, tile in enumerate(row) if tile == "S")
    distances = dict.fromkeys(queue, 0)

    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRECTIONS:
            new_x, new_y = x + dx, y + dy
            if maze[new_y][new_x] != "#" and (new_x, new_y) not in distances:
                distances[(new_x, new_y)] = distances[(x, y)] + 1
                queue.append((new_x, new_y))

    return distances


def a_star(maze: list[list[str]], start: tuple[tuple[int, int]]):
    distances = precalculate_shelter_distances(maze)

    moves_from_coordinate = {
        (x, y): [(x + dx, y + dy) if maze[y + dy][x + dx] != "#" else (x, y) for dx, dy in DIRECTIONS]
        for (x, y) in distances
    }

    open_list = [(calculate_heuristic(distances, start), 0, start)]
    seen = set()

    while open_list:
        f, g, current_coordinates = heapq.heappop(open_list)

        if current_coordinates in seen:
            continue

        if f == g:
            return g

        seen.add(current_coordinates)

        for direction_i in range(len(DIRECTIONS)):
            new_coordinates = tuple(moves_from_coordinate[coord][direction_i] for coord in current_coordinates)

            if new_coordinates in seen:
                continue

            heapq.heappush(open_list, (g + 1 + calculate_heuristic(distances, new_coordinates), g + 1, new_coordinates))

    raise ValueError("Failed to shelter robots")


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return do(data)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return du_hast(data)
