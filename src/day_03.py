from utils import load_input

DAY = 3


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    positions = []

    for y, row in enumerate(data):
        for x, field in enumerate(row):
            if field == "#":
                positions.append((x, y))

    n_squares = 0

    for i, (a_x, a_y) in enumerate(positions[:-3]):
        for b_x, b_y in positions[i+1:]:
            if a_y != b_y:
                break
            size = abs(a_x - b_x)

            new_y = a_y + size

            if new_y >= len(data):
                break

            if data[new_y][a_x] == "#" and data[new_y][b_x] == "#":
                n_squares += 1

    return n_squares


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    positions = []

    for y, row in enumerate(data):
        for x, field in enumerate(row):
            if field == "#":
                positions.append((x, y))

    n_squares = 0

    max_y = len(data) - 1
    max_x = len(data[0]) - 1

    for i, (a_x, a_y) in enumerate(positions):
        for b_x, b_y in positions[i+1: ]:
            if b_x <= a_x:
                continue

            dx = b_x - a_x
            dy = b_y - a_y

            c_x = a_x - dy
            c_y = a_y + dx

            if 0 <= c_x <= max_x and 0 <= c_y <= max_y:
                if data[c_y][c_x] != "#":
                    continue

                d_x = b_x - dy
                d_y = b_y + dx

                if 0 <= d_x <= max_x and 0 <= d_y <= max_y and data[d_y][d_x] == "#":
                    n_squares += 1

    return n_squares
