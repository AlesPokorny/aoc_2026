from enum import Enum, auto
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


class InstructionType(Enum):
    AT = auto()
    BETWEEN = auto()
    OFFSET = auto()


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    quantum_uncertainty_location = "X"

    points = set()
    instructions = []

    for row in data:
        components = row.split(" ")

        point = components[0]

        instruction = []

        if "at" in row:
            x, y = components[-1].split(",")
            instruction = [point, InstructionType.AT, (int(x), int(y))]
        elif "between" in row:
            point_a = components[-3]
            point_b = components[-1]
            points.add(point_a)
            points.add(point_b)
            instruction = [point, InstructionType.BETWEEN, (point_a, point_b)]
        else:
            dx, dy = components[2].split(",")
            point_a = components[-1]
            points.add(point_a)
            instruction = [point, InstructionType.OFFSET, (point_a, (int(dx), int(dy)))]

        instructions.append(instruction)
        points.add(point)

    points = {point: i for i, point in enumerate(sorted(points))}

    if quantum_uncertainty_location not in points:
        return (0, 0)
    matrix = []
    template_row = [0 for _ in range(len(points) + 1)]

    for instruction in instructions:
        row = template_row.copy()
        point = instruction[0]
        row[points[point]] = 1
        row[-1] = (0, 0)

        match instruction[1]:
            case InstructionType.AT:
                row[-1] = instruction[2]
            case InstructionType.BETWEEN:
                point_a, point_b = instruction[2]
                row[points[point_a]] = Fraction(-1, 2)
                row[points[point_b]] = Fraction(-1, 2)
            case InstructionType.OFFSET:
                point_a = instruction[2][0]
                row[points[point_a]] = -1
                row[-1] = instruction[2][1]

        matrix.append(row)

    result_matrix = []

    for i in range(len(points)):
        pivot = next((k for k, row in enumerate(matrix) if row[i] != 0), None)
        if pivot is None:
            continue

        matrix[0], matrix[pivot] = matrix[pivot], matrix[0]

        top_row = matrix[0]

        val = top_row[i]
        if val != 1:
            new_top_row = [Fraction(x, val) for x in top_row[:-1]]
            top_row_x, top_row_y = top_row[-1]
            new_top_row.append((Fraction(top_row_x, val), Fraction(top_row_y, val)))
            top_row = new_top_row

        top_row_x, top_row_y = top_row[-1]

        for j in range(1, len(matrix)):
            row = matrix[j]
            multiplier = -row[i]

            if multiplier == 0:
                continue

            row_x, row_y = row[-1]

            row = [a + multiplier * b for a, b in zip(row[:-1], top_row[:-1])]
            row.append((row_x + multiplier * top_row_x, row_y + multiplier * top_row_y))

            matrix[j] = row

        result_matrix.append((i, top_row))
        matrix.pop(0)

    values = {}
    location_i = points[quantum_uncertainty_location]
    for pivot, row in reversed(result_matrix):
        x, y = row[-1]
        for col, coef in enumerate(row[:-1]):
            if col == pivot or coef == 0:
                continue
            if col not in values:
                break
            vx, vy = values[col]
            x -= coef * vx
            y -= coef * vy
        else:
            if pivot == location_i:
                return (int(x), int(y))
            values[pivot] = (x, y)

    raise ValueError("Frustration!")
