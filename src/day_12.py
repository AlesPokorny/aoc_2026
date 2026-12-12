import heapq
from collections import deque

from utils import load_input

DAY = 12

DIRECTIONS = [(-1, 0), (1, 0), (0, 1), (0, -1)]


def parse_rooms(data: list[str]) -> dict[str, tuple[list[list[str]], list[list[str]]]]:
    rooms = {}

    room_starts = [(i, row[6]) for i, row in enumerate(data) if "Room" in row]
    room_size = (room_starts[1][0] - room_starts[0][0] - 5) // 2

    for start, room_name in room_starts:
        first_part_start = start + 2
        first_part_end = first_part_start + room_size

        second_part_start = first_part_end + 1
        second_part_end = second_part_start + room_size

        first_part = [list(row) for row in data[first_part_start:first_part_end]]
        second_part = [list(row) for row in data[second_part_start:second_part_end]]

        rooms[room_name] = (first_part, second_part)

    return rooms


def bfs(room: list[list[str]], start: tuple[int, int], doors: set[tuple[int, int]]) -> dict[tuple[int, int], int]:
    max_x = max_y = len(room) - 1

    queue = deque([(start, 0)])
    seen = set()

    result = {}

    while queue:
        (x, y), current_depth = queue.popleft()

        if (x, y) in seen:
            continue

        seen.add((x, y))

        if (x, y) in doors and (x, y) != start:
            result[(x, y)] = current_depth
            continue

        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if not 0 <= nx <= max_x or not 0 <= ny <= max_y:
                continue

            if room[ny][nx] == "#":
                continue

            queue.append(((nx, ny), current_depth + 1))

    return result


def do(
    rooms: dict[str, tuple[list[list[str]], list[list[str]]]],
    room_name: str,
    depth: int,
    cache: dict[tuple[str, int], dict[tuple[int, int], dict[tuple[int, int], int]]],
) -> dict[tuple[int, int], dict[tuple[int, int], int]]:
    if (room_name, depth) in cache:
        return cache[(room_name, depth)]

    if depth == 0:
        room_layout = rooms[room_name][1]
        max_x = max_y = len(room_layout) - 1
        mid = max_x // 2
        doors = set([(0, mid), (mid, max_y), (max_x, mid), (mid, 0)])  # noqa: C405
        distances_between_doors = {door: distances for door in doors if (distances := bfs(room_layout, door, doors))}

        cache[(room_name, depth)] = distances_between_doors
        return distances_between_doors

    room_pattern = rooms[room_name][0]
    room_size = len(room_pattern)
    child_size = room_size**depth

    graph = {}

    for cy, row in enumerate(room_pattern):
        for cx, child_name in enumerate(row):
            nx = cx * child_size
            ny = cy * child_size

            child_graph = do(rooms, child_name, depth - 1, cache)

            for (door_x, door_y), distances in child_graph.items():
                shifted_distances = {(x + nx, y + ny): distance for (x, y), distance in distances.items()}
                graph[(door_x + nx, door_y + ny)] = shifted_distances

    link_neighbors(graph)
    size = room_size ** (depth + 1)

    doors = {(x, y) for (x, y) in graph if x in (0, size - 1) or y in (0, size - 1)}

    distances_between_doors = {door: distances for door in doors if (distances := dijkstra(graph, door, doors))}

    cache[(room_name, depth)] = distances_between_doors
    return distances_between_doors


def dijkstra(
    graph: dict[tuple[int, int], dict[tuple[int, int], int]], start: tuple[int, int], targets: set[tuple[int, int]]
) -> dict[tuple[int, int], int]:
    queue = [(0, start)]
    seen = set()

    distances = {}

    while queue:
        current_distance, current = heapq.heappop(queue)

        if current in seen:
            continue

        seen.add(current)

        for neighbor, neighbor_distance in graph[current].items():
            tentative_distance = current_distance + neighbor_distance

            if neighbor not in distances or tentative_distance < distances[neighbor]:
                distances[neighbor] = tentative_distance
                heapq.heappush(queue, (tentative_distance, neighbor))

    return {door: distance for door, distance in distances.items() if door in targets and door != start}


def link_neighbors(graph: dict[tuple[int, int], dict[tuple[int, int], int]]):
    for x, y in graph:  # noqa: PLC0206, PLE1141
        for dx, dy in DIRECTIONS:
            nx, ny = x + dx, y + dy

            if (nx, ny) in graph:
                graph[(x, y)][(nx, ny)] = 1


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    rooms = parse_rooms(data)
    return min(v for d in do(rooms, "T", 9, {}).values() for v in d.values())


def part_2(is_test: bool) -> int:
    return "Merry Christmas!"
