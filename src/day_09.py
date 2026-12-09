from collections import defaultdict, deque
from copy import deepcopy

from utils import load_input

DAY = 9

DIRS = {
    "|": [(0, -1), (0, 1)],
    "-": [(-1, 0), (1, 0)],
    "F": [(1, 0), (0, 1)],
    "7": [(-1, 0), (0, 1)],
    "L": [(1, 0), (0, -1)],
    "J": [(-1, 0), (0, -1)],
}

NEIGHBORS = [(-1, 0), (1, 0), (0, 1), (0, -1)]

TRACE_PRICES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

Coord = tuple[int, int]
Edge = tuple[Coord, Coord]


def deduce_traces(board: list[list[str]]) -> list[list[str]]:
    fixed_trace = True

    while fixed_trace:
        fixed_trace = False
        for y in range(len(board)):
            for x in range(len(board[0])):
                if board[y][x] != ".":
                    continue

                up = down = left = right = True
                maybe_left = maybe_down = maybe_right = maybe_up = False

                if y == 0:
                    up = False

                if x == 0:
                    left = False

                if y == len(board) - 1:
                    down = False

                if x == len(board[0]) - 1:
                    right = False

                if up:
                    above_tile = board[y - 1][x]
                    if above_tile == ".":
                        maybe_up = True
                        up = False
                    elif above_tile not in ["|", "F", "7"]:
                        up = False

                if left:
                    left_tile = board[y][x - 1]
                    if left_tile == ".":
                        maybe_left = True
                        left = False
                    elif left_tile not in ["-", "L", "F"]:
                        left = False

                if right:
                    right_tile = board[y][x + 1]
                    if right_tile == ".":
                        maybe_right = True
                        right = False
                    elif right_tile not in ["-", "J", "7"]:
                        right = False

                if down:
                    down_tile = board[y + 1][x]
                    if down_tile == ".":
                        maybe_down = True
                        down = False
                    elif down_tile not in ["|", "L", "J"]:
                        down = False

                n_sure = left + right + up + down
                n_maybe = maybe_left + maybe_down + maybe_right + maybe_up

                if n_sure != 2 and n_sure + n_maybe != 2:
                    continue

                if n_sure != 2:
                    left = left or maybe_left
                    right = right or maybe_right
                    down = down or maybe_down
                    up = up or maybe_up

                fixed_trace = True

                if up:
                    if left:
                        board[y][x] = "J"
                    if down:
                        board[y][x] = "|"
                    if right:
                        board[y][x] = "L"
                elif left:
                    if down:
                        board[y][x] = "7"
                    if right:
                        board[y][x] = "-"
                elif down and right:
                    board[y][x] = "F"

    return board


def get_price(board: list[list[str]]) -> int:
    return sum(
        (y + 1 + x * 1000) * TRACE_PRICES[trace]
        for y, row in enumerate(board)
        for x, trace in enumerate(row)
        if trace not in (".", "#")
    )


def find_gaps(board: list[list[str]]) -> list[list[Coord]]:
    max_x = len(board[0])
    max_y = len(board)

    gaps = []
    seen = set()

    for y, row in enumerate(board):
        for x, tile in enumerate(row):
            if tile != "." or (x, y) in seen:
                continue

            gap = []
            queue = deque([(x, y)])
            seen.add((x, y))

            while queue:
                gap_x, gap_y = queue.pop()
                gap.append((gap_x, gap_y))

                for dx, dy in NEIGHBORS:
                    new_x = gap_x + dx
                    new_y = gap_y + dy

                    if not 0 <= new_x < max_x or not 0 <= new_y < max_y:
                        continue

                    if (new_x, new_y) in seen or board[new_y][new_x] != ".":
                        continue

                    seen.add((new_x, new_y))
                    queue.append((new_x, new_y))

            gaps.append(gap)

    return gaps


def get_square_around_gap(board: list[list[str]], gap: list[Coord]) -> tuple[list[list[str]], int, int]:
    min_x = max(min(x for x, _ in gap) - 1, 0)
    min_y = max(min(y for _, y in gap) - 1, 0)
    max_x = min(max(x for x, _ in gap) + 1, len(board[0]) - 1)
    max_y = min(max(y for _, y in gap) + 1, len(board) - 1)

    return [row[min_x : max_x + 1] for row in board[min_y : max_y + 1]], min_x, min_y


def get_possibilities_for_tile(board: list[list[str]], coord: Coord) -> list[str]:
    x, y = coord

    max_x = len(board[0])
    max_y = len(board)

    neighbor_possibilities = [
        (
            (-1, 0, ("L", "F", "-", ".")),
            (0, 1, ("|", "L", "J", ".")),
            (1, 0, ("-", "7", "J")),
            (0, -1, ("|", "F", "7")),
            "7",
        ),
        (
            (-1, 0, ("L", "F", "-", ".")),
            (0, -1, ("|", "F", "7", ".")),
            (1, 0, ("-", "7", "J")),
            (0, 1, ("|", "L", "J")),
            "J",
        ),
        (
            (1, 0, ("7", "J", "-", ".")),
            (0, 1, ("|", "L", "J", ".")),
            (-1, 0, ("-", "F", "L")),
            (0, -1, ("|", "F", "7")),
            "F",
        ),
        (
            (1, 0, ("7", "J", "-", ".")),
            (0, -1, ("|", "F", "7", ".")),
            (-1, 0, ("-", "F", "L")),
            (0, 1, ("|", "L", "J")),
            "L",
        ),
        (
            (1, 0, ("7", "J", "-", ".")),
            (-1, 0, ("-", "F", "L", ".")),
            (0, 1, ("|", "L", "J")),
            (0, -1, ("|", "F", "7")),
            "-",
        ),
        (
            (0, 1, ("|", "J", "L", ".")),
            (0, -1, ("|", "F", "7", ".")),
            (1, 0, ("-", "7", "J")),
            (-1, 0, ("-", "F", "L")),
            "|",
        ),
    ]

    tile_possibilities = []

    for connect_a, connect_b, avoid_a, avoid_b, tile_option in neighbor_possibilities:
        connects = True
        for dx, dy, allowed_tiles in (connect_a, connect_b):
            new_x, new_y = x + dx, y + dy
            if not 0 <= new_x < max_x or not 0 <= new_y < max_y or board[new_y][new_x] not in allowed_tiles:
                connects = False
                break

        if not connects:
            continue

        blocked = False
        for dx, dy, forbidden_tiles in (avoid_a, avoid_b):
            new_x, new_y = x + dx, y + dy
            if 0 <= new_x < max_x and 0 <= new_y < max_y and board[new_y][new_x] in forbidden_tiles:
                blocked = True
                break

        if not blocked:
            tile_possibilities.append(tile_option)

    return tile_possibilities


def find_traces_for_gap(board: list[list[str]], gap: list[Coord]) -> list[list[str]]:
    baby_board, offset_x, offset_y = get_square_around_gap(board, gap)
    local_gap = [(x - offset_x, y - offset_y) for x, y in gap]

    traces = []
    queue = [baby_board]

    while queue:
        current = queue.pop()
        open_coord = next(((x, y) for x, y in local_gap if current[y][x] == "."), None)

        if open_coord is None:
            traces.append([current[y][x] for x, y in local_gap])
            continue

        x, y = open_coord
        for tile in get_possibilities_for_tile(current, coord=(x, y)):
            next_board = deepcopy(current)
            next_board[y][x] = tile
            queue.append(deduce_traces(next_board))

    return traces


def connects_outside(board: list[list[str]], x: int, y: int, dx: int, dy: int) -> bool:
    new_x, new_y = x + dx, y + dy
    if not 0 <= new_x < len(board[0]) or not 0 <= new_y < len(board):
        return False
    return (-dx, -dy) in DIRS.get(board[new_y][new_x], [])


def get_pairing(board: list[list[str]], gap: list[Coord], traces: list[str]) -> frozenset | None:
    tiles = dict(zip(gap, traces))

    entries = [
        ((x, y), (dx, dy)) for (x, y), tile in tiles.items() for dx, dy in DIRS[tile] if (x + dx, y + dy) not in tiles
    ]

    required = {
        ((x, y), (dx, dy))
        for x, y in tiles
        for dx, dy in NEIGHBORS
        if (x + dx, y + dy) not in tiles and connects_outside(board, x, y, dx, dy)
    }

    if set(entries) != required:
        return None

    visited = set()
    pairs = set()
    paired_edges = set()

    for start in entries:
        if start in paired_edges:
            continue

        (x, y), (dx, dy) = start
        visited.add((x, y))

        while True:
            direction_a, direction_b = DIRS[tiles[(x, y)]]
            dx, dy = direction_b if direction_a == (dx, dy) else direction_a

            new_x, new_y = x + dx, y + dy
            if (new_x, new_y) not in tiles:
                break

            x, y = new_x, new_y
            visited.add((x, y))
            dx, dy = -dx, -dy

        end = ((x, y), (dx, dy))
        paired_edges.update((start, end))
        pairs.add((start, end))

    if len(visited) < len(tiles):
        return None

    # I guess that's how we hash sets now ¯\_(ツ)_/¯
    return frozenset(pairs)


def get_fixed_piece_ends(board: list[list[str]], gaps: list[list[Coord]]) -> dict[Edge, Edge]:
    gap_cells = {coord for gap in gaps for coord in gap}
    max_x = len(board[0])
    max_y = len(board)

    other_end = {}

    for x, y in gap_cells:
        for dx, dy in NEIGHBORS:
            trace_x, trace_y = x + dx, y + dy

            if (trace_x, trace_y) in gap_cells or not 0 <= trace_x < max_x or not 0 <= trace_y < max_y:
                continue

            if (-dx, -dy) not in DIRS.get(board[trace_y][trace_x], []):
                continue

            start = ((x, y), (dx, dy))
            if start in other_end:
                continue

            came_from = (-dx, -dy)
            while True:
                direction_a, direction_b = DIRS[board[trace_y][trace_x]]
                step_x, step_y = direction_b if direction_a == came_from else direction_a

                next_x, next_y = trace_x + step_x, trace_y + step_y
                if (next_x, next_y) in gap_cells:
                    end = ((next_x, next_y), (-step_x, -step_y))
                    break

                trace_x, trace_y = next_x, next_y
                came_from = (-step_x, -step_y)

            other_end[start] = end
            other_end[end] = start

    return other_end


def join_paths(end_of: dict[Edge, Edge], pairing: frozenset, n_connected: int, total_pairs: int) -> list | None:
    changes = []

    for pair in pairing:
        edge_a, edge_b = tuple(pair)

        if end_of[edge_a] == edge_b and n_connected + len(changes) + 1 != total_pairs:
            restore_changes(end_of, changes)
            return None

        end_a, end_b = end_of[edge_a], end_of[edge_b]
        changes.append((end_a, end_of[end_a], end_b, end_of[end_b]))
        end_of[end_a], end_of[end_b] = end_b, end_a

    return changes


def restore_changes(end_of: dict[Edge, Edge], changes: list) -> None:
    for end_a, old_a, end_b, old_b in reversed(changes):
        end_of[end_a], end_of[end_b] = old_a, old_b


def can_pairing_be_chosen(end_of: dict[Edge, Edge], pairing: frozenset, n_connected: int, total_pairs: int) -> bool:
    changes = join_paths(end_of, pairing, n_connected, total_pairs)
    if changes is None:
        return False

    restore_changes(end_of, changes)
    return True


def find_single_loop(
    grouped: list[dict[frozenset, list[list[str]]]], other_end: dict[Edge, Edge]
) -> list[frozenset] | None:
    total_pairs = sum(len(next(iter(groups))) for groups in grouped)
    pairings = [list(groups) for groups in grouped]

    queue = [(dict(other_end), [None] * len(grouped), frozenset(range(len(grouped))), 0)]

    while queue:
        end_of, choice, undecided, n_connected = queue.pop()

        if not undecided:
            return choice

        best_gap, best_options = None, None
        dead_end = False
        for gap_id in undecided:
            options = [
                pairing
                for pairing in pairings[gap_id]
                if can_pairing_be_chosen(end_of, pairing, n_connected, total_pairs)
            ]

            if not options:
                dead_end = True
                break

            if best_gap is None or len(options) < len(best_options):
                best_gap, best_options = gap_id, options
                if len(options) == 1:
                    break

        if dead_end:
            continue

        for pairing in reversed(best_options):
            next_end_of = dict(end_of)
            join_paths(next_end_of, pairing, n_connected, total_pairs)

            next_choice = choice.copy()
            next_choice[best_gap] = pairing

            queue.append((next_end_of, next_choice, undecided - {best_gap}, n_connected + len(pairing)))

    return None


def deduce_the_rest(board: list[list[str]]) -> list[list[str]]:
    gaps = find_gaps(board)

    grouped = []
    for gap in gaps:
        groups = defaultdict(list)

        for trace in find_traces_for_gap(board, gap):
            pairing = get_pairing(board, gap, trace)
            if pairing is not None:
                groups[pairing].append(trace)

        grouped.append(groups)

    choice = find_single_loop(grouped, get_fixed_piece_ends(board, gaps))
    if choice is None:
        raise ValueError("Shoot me")

    for gap, groups, pairing in zip(gaps, grouped, choice):
        for (x, y), tile in zip(gap, groups[pairing][0]):
            board[y][x] = tile

    return board


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    board = [list(row) for row in data]

    board = deduce_traces(board)

    return get_price(board)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    board = [list(row) for row in data]

    board = deduce_traces(board)
    board = deduce_the_rest(board)

    return get_price(board)
