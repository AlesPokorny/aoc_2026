import importlib

import pytest


@pytest.mark.parametrize(
    "day, part, is_test, expected_result",
    [
        (1, 1, True, 186276),
        (1, 1, False, 164978112),
        (1, 2, True, 193050),
        (1, 2, False, 115458408),
        (2, 1, True, 16),
        (2, 1, False, 3960),
        (2, 2, True, 32),
        (2, 2, False, 6445),
    ],
)
def test_everything_because_why_not(day, part, is_test, expected_result):
    day_module = importlib.import_module(f"src.day_{day:02d}")

    if part not in [1, 2]:
        raise ValueError("Typo, you dumb dumb")
    
    method = day_module.part_1 if part == 1 else day_module.part_2

    assert method(is_test) == expected_result
