import itertools
import math
from collections import defaultdict

from utils import load_input

DAY = 11


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    acc = 2026

    for row in data:
        _, instruction = row.split(" = ")
        if "if" in instruction:
            instruction += " else acc"
        acc = eval(instruction)

    return acc


def merge_ranges(ranges: list[tuple[float, float, int]]) -> list[tuple[float, float, int]]:
    changes = defaultdict(int)
    for start, end, count in ranges:
        changes[start] += count
        changes[end + 1] -= count

    merged = []
    current = 0
    points = sorted(changes)

    for point, next_point in itertools.pairwise(points):
        current += changes[point]

        if current == 0:
            continue

        if merged and merged[-1][2] == current and merged[-1][1] == point - 1:
            merged[-1] = (merged[-1][0], next_point - 1, current)
        else:
            merged.append((point, next_point - 1, current))

    return merged


def part_2(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    ranges = [(-math.inf, math.inf, 1)]

    for row in data:
        _, instruction = row.split(" = ")
        has_condition = "if" in instruction
        operation = instruction.split(" if ")[0]
        if has_condition:
            threshold = int(instruction.split(" ")[-1])
            is_lower_than = "<" in instruction

            if is_lower_than:
                run_start, run_end = -math.inf, threshold - 1
                skip_start, skip_end = threshold, math.inf
            else:
                run_start, run_end = threshold + 1, math.inf
                skip_start, skip_end = -math.inf, threshold

        new_ranges = []
        for start, end, count in ranges:
            if not has_condition:
                new_start, new_end = eval(operation, {"acc": start}), eval(operation, {"acc": end})
                new_ranges.append((min(new_start, new_end), max(new_start, new_end), count))
                continue

            run_start_per_range = max(start, run_start)
            run_end_per_range = min(end, run_end)

            skip_start_per_range = max(start, skip_start)
            skip_end_per_range = min(end, skip_end)

            if run_start_per_range <= run_end_per_range:
                new_start = eval(operation, {"acc": run_start_per_range})
                new_end = eval(operation, {"acc": run_end_per_range})
                new_ranges.append((min(new_start, new_end), max(new_start, new_end), count))

            if skip_start_per_range <= skip_end_per_range:
                new_ranges.append((skip_start_per_range, skip_end_per_range, count))

        ranges = merge_ranges(new_ranges)

    return sum(count for start, end, count in ranges if start <= 2026 <= end)
