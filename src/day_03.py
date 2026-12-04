from bisect import bisect

from utils import load_input

DAY = 3


def get_tree_xs_by_row(data: list[str]) -> list[list[int]]:
    return [[x for x, field in enumerate(row) if field == "#"] for row in data]


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    tree_xs_by_row = get_tree_xs_by_row(data)

    n_squares = 0

    for a_y, a_xs in enumerate(tree_xs_by_row[:-1]):
        for i, a_x in enumerate(a_xs[:-1]):
            for b_x in a_xs[i + 1 :]:
                size = b_x - a_x
                new_y = a_y + size

                if new_y >= len(data):
                    break

                if data[new_y][a_x] == "#" and data[new_y][b_x] == "#":
                    n_squares += 1

    return n_squares


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    tree_xs_by_row = get_tree_xs_by_row(data)
    max_y = len(data) - 1
    n_squares = 0

    for a_y, a_xs in enumerate(tree_xs_by_row[:-1]):
        y_space_left = max_y - a_y

        for a_x in a_xs:
            for dy, row in enumerate(tree_xs_by_row[a_y : a_y + min(a_x, y_space_left - 1) + 1]):
                b_y = dy + a_y

                lo = bisect(row, a_x)
                hi = bisect(row, a_x + y_space_left - dy)
                for b_x in row[lo:hi]:
                    dx = b_x - a_x
                    if data[a_y + dx][a_x - dy] == "#" and data[b_y + dx][b_x - dy] == "#":
                        n_squares += 1

    return n_squares
