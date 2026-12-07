import pytest

from text_stats import word_counts, top_words, format_report


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", {}),
        (
            "Tyler is awesome. everyone likes tyler",
            {"tyler": 2, "is": 1, "awesome": 1, "everyone": 1, "likes": 1},
        ),
        ("Tyler! tyler- -tyler", {"tyler": 3}),
        ("Tyler is cool cool --", {"tyler": 1, "is": 1, "cool": 2}),
    ],
)
def test_word_counts(text, expected):
    assert word_counts(text) == expected


@pytest.mark.parametrize(
    "words, n, expected",
    [
        (
            {"tyler": 2, "is": 1, "awesome": 1, "everyone": 1, "likes": 1},
            2,
            [("tyler", 2), ("awesome", 1)],
        ),
        (
            {"tyler": 2, "is": 1, "awesome": 1, "everyone": 1, "likes": 1},
            6,
            [("tyler", 2), ("awesome", 1), ("everyone", 1), ("is", 1), ("likes", 1)],
        ),
        ({"tyler": 2, "awesome": 2}, 2, [("awesome", 2), ("tyler", 2)]),
    ],
)
def test_top_words(words, n, expected):
    assert top_words(words, n) == expected


def test_top_words_0_error():
    with pytest.raises(ValueError) as exc:
        top_words({"tyler": 2, "awesome": 2}, 0)
    assert str(exc.value) == "n needs to be greater than 0. You gave 0"


def test_top_words_negative_error():
    with pytest.raises(ValueError) as exc:
        top_words({"tyler": 2, "awesome": 2}, -1)
    assert str(exc.value) == "n needs to be greater than 0. You gave -1"


def test_top_words_no_words():
    with pytest.raises(ValueError) as exc:
        top_words({}, 2)
    assert str(exc.value) == "the word count is empty"


def test_format_report():
    words = [("tyler", 2), ("awesome", 1), ("everyone", 1), ("is", 1), ("likes", 1)]
    expected = [
        "1. tyler: 2",
        "2. awesome: 1",
        "3. everyone: 1",
        "4. is: 1",
        "5. likes: 1",
    ]
    assert (format_report(words)) == expected


def test_format_report_no_words():
    words = []
    expected = []
    assert (format_report(words)) == expected
