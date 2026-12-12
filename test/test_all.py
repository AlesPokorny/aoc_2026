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
        (3, 1, True, 91),
        (3, 1, False, 387),
        (3, 2, True, 196),
        (3, 2, False, 1916),
        (4, 1, True, 31),
        (4, 1, False, 8221),
        (4, 2, True, 16),
        (4, 2, False, 1837),
        (5, 1, True, 4268),
        (5, 1, False, 17816),
        (5, 2, True, 35332647),
        (5, 2, False, 39998223),
        (6, 1, True, 6),
        (6, 1, False, 1360),
        (6, 2, True, (12, 22)),
        (6, 2, False, (46, 37)),
        (7, 1, True, (10185, 13797)),
        (7, 1, False, (16477, 15111)),
        (7, 2, True, (0, 0)),
        (7, 2, False, (15797, 15050)),
        (8, 1, True, "dceacbed"),
        (8, 1, False, "sdpbwhcbpghcssbw"),
        (8, 2, True, "edebcaac"),
        (8, 2, False, "dppcsdpghwbsdpgc"),
        (9, 1, True, 1853455),
        (9, 1, False, 7900614718),
        (9, 2, True, 2663193),
        (9, 2, False, 8724107804),
        (10, 1, True, 48384),
        (10, 1, False, 34637611008),
        (10, 2, True, 21 * 16 * 34),
        (10, 2, False, 635796000),
        (11, 1, True, 3545),
        (11, 1, False, 309390566),
        (11, 2, True, 40),
        (11, 2, False, 235077761236140),
        (12, 1, True, 19472200),
        (12, 1, False, 886941768387302),
        (12, 2, True, "Merry Christmas!"),
        (12, 2, False, "Merry Christmas!"),
    ],
)
def test_everything_because_why_not(day, part, is_test, expected_result):
    day_module = importlib.import_module(f"src.day_{day:02d}")

    if part not in [1, 2]:
        raise ValueError("Typo, you dumb dumb")

    method = day_module.part_1 if part == 1 else day_module.part_2

    assert method(is_test) == expected_result
