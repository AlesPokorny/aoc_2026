from utils import load_input

DAY = 4


def shortest_sequence(barcode: str) -> int:
    for pattern_size in range(1, len(barcode) + 1):
        for first_letter_index in range(pattern_size):
            letters = set(barcode[first_letter_index::pattern_size])
            letters.discard("?")
            if len(letters) > 1:
                break
        else:
            return pattern_size
    return 0


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return sum(map(shortest_sequence, data))


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    return shortest_sequence("".join(data))
