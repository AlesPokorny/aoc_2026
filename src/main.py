import importlib
import time
from datetime import date


def timed(label: str, func: callable, *args) -> float:
    start = time.perf_counter()
    result = func(*args)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"{label}: {result}  ({elapsed_ms:.5f} ms)")
    return elapsed_ms


def run_all():
    today = date.today()
    n_days = min((today - date(2026, 12, 1)).days + 1, 12)

    times = []

    for day in range(n_days, n_days + 1):
        day_module = importlib.import_module(f"day_{day:02d}")

        print(f"------- DAY {day} -------")
        timed("Part 1 - Test", day_module.part_1, True)
        p1_time = timed("Part 1 - Real", day_module.part_1, False)
        timed("Part 2 - Test", day_module.part_2, True)
        p2_time = timed("Part 2 - Real", day_module.part_2, False)

        times.append(p1_time + p2_time)

    total_time = sum(times)
    max_time = max(enumerate(times), key=lambda x: x[1])

    print("----- TIMES -----")
    print(f"Total Real Time: {total_time:.5f} ms")
    print(f"Max Real Time: {max_time[1]:.5f} ms on day {max_time[0] + 1}")


if __name__ == "__main__":
    run_all()
