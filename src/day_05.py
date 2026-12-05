import math
from collections import deque

from utils import load_input

DAY = 5


def bfs(data: list[str], max_depth: int, max_digits: int) -> int:
    buttons = data[0].replace("[", "").replace("]", "").split(" ")

    queue = deque([(0, 1)])
    results = set()

    while len(queue) > 0:
        current_value, depth = queue.popleft()

        if depth > max_depth:
            continue

        for button in buttons:
            new_value = use_button(current_value, button)

            if new_value > 0 and int(math.log10(new_value)) + 1 <= max_digits:
                # prevents double hashing
                l = len(results)
                results.add(new_value)
                if l != len(results):
                    queue.append((new_value, depth + 1))

    return sum(results)


def use_button(current_val: int, button: str) -> int:
    if button == "bksp":
        x = str(current_val)
        if len(x) == 1:
            return 0
        return int(x[:-1])

    if button == "oct":
        return int(oct(current_val)[2:])

    if "->" in button:
        return int(str(current_val).replace(button[0], button[-1]))

    if button[0] == "/":
        return current_val // int(button[1])

    if button[0] == "*":
        return current_val * int(button[1])

    return int(str(current_val) + button)


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    return bfs(data, max_depth=3, max_digits=2**32)


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)
    return bfs(data, max_depth=2**32, max_digits=4)
