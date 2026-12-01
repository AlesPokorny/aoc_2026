import math
from collections import Counter

from utils import load_input

DAY = 1


def do_the_thing(data: list[str], get_most_common: bool) -> int:
    counter = Counter(data)
    most_common = counter.most_common()

    stuffs = most_common[:3] if get_most_common else most_common[-3:]

    return math.prod([int(k) for k, _ in stuffs])


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    return do_the_thing(data, get_most_common=True)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    return do_the_thing(data, get_most_common=False)
