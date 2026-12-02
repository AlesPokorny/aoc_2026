from utils import load_input

DAY = 2


def calculate_distance(program: list[str]) -> int:
    d = {c: v for v, c in enumerate("roygbv")}

    distance = 0
    prev_i = 0

    for waypoint in program:
        i = d[waypoint]

        if i < prev_i:
            distance += i + (6 - prev_i)
        elif i == prev_i:
            distance += 6
        else:
            distance += i - prev_i

        prev_i = i
    return distance


def part_1(is_test: bool) -> int:
    program = load_input(DAY, is_test)[0]

    return calculate_distance(program)


def part_2(is_test: bool) -> int:
    program = load_input(DAY, is_test)[0]

    distance = 1
    offset = 0
    for c in "rvbgyo":
        n = program.count(c)

        if n != 0:
            distance += (n - 1) * 6 + (5-offset)
            offset = 0
        else:
            offset += 1

    return distance
