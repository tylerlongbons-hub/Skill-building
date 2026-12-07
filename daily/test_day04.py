import pytest

from day04 import score_map


@pytest.mark.parametrize(
    "names, scores, expected",
    [
        ([], [], {}),
        (["tyler"], [90], {"tyler": 90}),
        (["tyler", "kassie"], [90, 100], {"tyler": 90, "kassie": 100}),
        (["tyler", "kassie", "tim"], [90, 100], {"tyler": 90, "kassie": 100}),
        (["tyler", "kassie"], [90, 100, 80], {"tyler": 90, "kassie": 100}),
        (["tyler", "kassie", "tyler"], [90, 100, 98], {"tyler": 98, "kassie": 100}),
    ],
)
def test_score_map(names, scores, expected):
    assert score_map(names, scores) == expected


def test_lists_dont_change():
    names = ["tyler", "kassie"]
    scores = [90, 100]
    score_map(names, scores)
    assert names == ["tyler", "kassie"]
    assert scores == [90, 100]
