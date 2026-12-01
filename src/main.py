import importlib
from datetime import date


def run_all():
    today = date.today()
    n_days = min((today - date(2026, 12, 1)).days + 1, 12)

    for day in range(1, n_days + 1):
        day_module = importlib.import_module(f"day_{day:02d}")

        print(f"------- DAY {day} -------")
        print(f"Part 1 - Test: {day_module.part_1(True)}")
        print(f"Part 1 - Real: {day_module.part_1(False)}")
        print(f"Part 2 - Test: {day_module.part_2(True)}")
        print(f"Part 2 - Real: {day_module.part_2(False)}")


if __name__ == "__main__":
    run_all()
