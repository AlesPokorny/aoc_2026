from utils import load_input

DAY = 4


def shortest_sequence(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        pattern = ["?"] * pattern_length
        is_valid = True

        for char_i, char in enumerate(barcode):
            if char == "?":
                continue

            pattern_letter = pattern[char_i % pattern_length]
            if pattern_letter == char:
                continue
            if pattern_letter == "?":
                pattern[char_i % pattern_length] = char
                continue

            is_valid = False
            break

        if is_valid:
            return pattern_length

    return pattern_length


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return sum(map(shortest_sequence, data))


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return shortest_sequence("".join(data))
