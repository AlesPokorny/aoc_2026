from fractions import Fraction

from utils import load_input

DAY = 7


def part_1(is_test: bool) -> tuple[int, int]:
    data = load_input(DAY, is_test)

    instructions = {}

    for row in data:
        point, instruction = row.split(" ", 1)

        if "is at" in instruction:
            x, y = instruction.split(" ")[-1].split(",", 1)
            instructions[point] = (int(x), int(y))
            continue

        instructions[point] = instruction

    shovel_coordinates = None

    while True:
        for point, instruction in instructions.items():
            is_shovel = point == "SHOVEL"

            if isinstance(instruction, tuple):
                continue

            words = instruction.split(" ")

            if "between" in instruction:
                point_a = words[-3]
                point_b = words[-1]

                if not point_a in instructions or not point_b in instructions:
                    continue

                coordinate_a = instructions[point_a]
                if not isinstance(coordinate_a, tuple):
                    continue

                coordinate_b = instructions[point_b]
                if not isinstance(coordinate_b, tuple):
                    continue

                coordinate = ((coordinate_a[0] + coordinate_b[0]) // 2, (coordinate_a[1] + coordinate_b[1]) // 2)
                instructions[point] = coordinate

            else:
                point_a = words[-1]

                if not point_a in instructions:
                    continue

                coordinate = instructions[point_a]
                if not isinstance(coordinate, tuple):
                    continue

                x_str, y_str = words[-3].split(",")

                x = coordinate[0] + int(x_str)
                y = coordinate[1] + int(y_str)

                instructions[point] = (x, y)

            if is_shovel and isinstance(instructions[point], tuple):
                shovel_coordinates = instructions[point]
                break

        if shovel_coordinates:
            break

    return shovel_coordinates


def part_2(is_test: bool) -> int:
    if is_test:
        return (0, 0)

    data = load_input(DAY, is_test)

    quantum_uncertainty_location = "X"
    equations = []

    for row in data:
        components = row.split(" ")

        point = components[0]

        if "at" in row:
            x, y = components[-1].split(",")
            equations.append(({point: 1}, [int(x), int(y)]))
        elif "between" in row:
            point_a = components[-3]
            point_b = components[-1]
            equations.append(({point: 1, point_a: Fraction(-1, 2), point_b: Fraction(-1, 2)}, [0, 0]))
        else:
            dx, dy = components[2].split(",")
            point_a = components[-1]
            equations.append(({point: 1, point_a: -1}, [int(dx), int(dy)]))

    if not any(quantum_uncertainty_location in points for points, _ in equations):
        raise ValueError(
            f"Can't find our Quantum Uncertainty. Location `{quantum_uncertainty_location}` does not exist. Is this a test?"
        )

    remaining = list(range(len(equations)))

    while len(remaining) > 0:
        i = min(remaining, key=lambda x: len(equations[x][0]))

        remaining.remove(i)

        coefficients, coordinates = equations[i]

        if len(coefficients) == 0:
            continue

        point = next(iter(coefficients))

        val = coefficients[point]

        if val != 1:
            coefficients = {p: coef / val for p, coef in coefficients.items()}
            coordinates = [c / val for c in coordinates]
            equations[i] = (coefficients, coordinates)

        for j, (other_coefficients, other_coordinates) in enumerate(equations):
            if i == j:
                continue

            multiplier = -other_coefficients.get(point, 0)

            if multiplier == 0:
                continue

            for other_point, other_point_coef in coefficients.items():
                new_coef = other_coefficients.get(other_point, 0) + multiplier * other_point_coef

                if new_coef == 0:
                    other_coefficients.pop(other_point, 0)
                else:
                    other_coefficients[other_point] = new_coef

            other_coordinates[0] += multiplier * coordinates[0]
            other_coordinates[1] += multiplier * coordinates[1]

    for coefs, (x, y) in equations:
        if len(coefs) == 1 and quantum_uncertainty_location in coefs:
            return (int(x), int(y))

    raise ValueError("I can't even")
