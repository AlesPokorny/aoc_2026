import math

from utils import load_input

DAY = 8


def parse_data(data: list[str]) -> tuple[str, int, int]:
    pw = data[0].split(" ")[1]
    pw_start = int(data[1].split(" ")[-1])
    pw_length = int(data[2].split(" ")[-1])

    return (pw, pw_start, pw_length)


def get_full_string_till_length(pw: str, length: int) -> str:
    i = 0
    while len(pw) < length:
        pw += pw[i : i + i + 1][::-1]
        i += 1

    return pw


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    pw, pw_start, pw_length = parse_data(data)

    return get_full_string_till_length(pw, pw_start + pw_length)[pw_start - 1 : pw_start + pw_length - 1]


def find_start_for_length(desired_length: int, base_len: int) -> int:
    # i*(i+1)/2 = desired_length
    d = desired_length - base_len
    i = (math.isqrt(8 * d + 1) - 1) // 2
    return 2 * i - (d - i * (i + 1) // 2)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    pw, pw_start, pw_length = parse_data(data)

    actual_start = pw_start + 10**14 - 1

    needed_length = actual_start + pw_length
    n_runs = 1
    while needed_length > 1000:
        needed_length = find_start_for_length(needed_length - 1, len(pw)) + pw_length
        n_runs += 1

    early_start = needed_length - pw_length

    full_string = get_full_string_till_length(pw, early_start + pw_length + 1)

    return full_string[early_start : early_start + pw_length][:: -1 if n_runs % 2 == 0 else 1]
