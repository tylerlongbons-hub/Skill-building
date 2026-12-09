import pytest
import re
from pathlib import Path
from day06 import read_amounts_file


@pytest.mark.parametrize(
    "contents, expected",
    [
        ("", ([], 0)),
        ("2\n", ([2.0], 0)),
        ("$2.0\n", ([2.0], 0)),
        ("1\n$2\n", ([1.0, 2.0], 0)),
        ("abc\n-1\n", ([], 2)),
        ("5.5\n-2\n1\nacb\n", ([5.5, 1.0], 2)),
        ("3\n\n2\n-4", ([3.0, 2.0], 1)),
        (" 2.5 \n3\n-2", ([2.5, 3.0], 1)),
        ("\n\n \n", ([], 0)),
    ],
)
def test_read_amounts_file(tmp_path, contents, expected):
    file = tmp_path / "data.txt"
    file.write_text(contents, encoding="utf-8")
    assert read_amounts_file(file) == expected


def test_file_not_found_error(tmp_path: Path):
    missing = tmp_path / "nope.txt"
    with pytest.raises(
        FileNotFoundError, match=re.escape(f"File not found: {missing}")
    ):
        read_amounts_file(missing)


def test_text_is_not_changed(tmp_path: Path):
    contents = "3\n\n2\n-4"
    file = tmp_path / "data.txt"
    file.write_text(contents, encoding="utf-8")
    read_amounts_file(file)
    assert file.read_text(encoding="utf-8") == contents
