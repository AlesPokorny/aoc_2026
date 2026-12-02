from utils import load_input

DAY = 2


def calculate_distance(program: list[str]) -> int:
    d = {c: v for v, c in enumerate("roygbv")}

    distance = 0
    prev_i = 0

    for waypoint in program:
        i = d[waypoint]

        distance += (i - prev_i - 1) % 6 + 1

        prev_i = i
    return distance


def part_1(is_test: bool) -> int:
    program = load_input(DAY, is_test)[0]
    return calculate_distance(program)


def part_2(is_test: bool) -> int:
    program = load_input(DAY, is_test)[0]

    n_unique = len(set(program))

    distance = len(program) * 6 - (n_unique - 1) - (6 - n_unique) 

    for c in "oygbvr":
        if c in program:
            break

        distance += 1

    return distance
