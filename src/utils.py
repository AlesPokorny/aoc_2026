from pathlib import Path


def load_input(day: int, is_test: bool) -> list[str]:
    folder_path = Path("data", "test" if is_test else "real")
    with open(folder_path / f"{day:02d}.txt", "r") as f:
        lines = f.read().splitlines()

    return lines
