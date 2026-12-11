import pytest
import re
from pathlib import Path
from day07 import load_csv_amounts

HEADER = "date,category,description,amount\n"


@pytest.mark.parametrize(
    "content, expected",
    [
        ("2026-12-01,Food,Lunch,$5\n", ([5.0], 0)),
        ("2026-12-01,Food,Lunch,$5\n2026-12-01,Fun,Concert,$50\n", ([5.0, 50.0], 0)),
        (
            "2026-12-01,Food,Lunch,$5\n2026-12-02,Fun,Concert,$50\n2026-12-03,Luxury,Watch, $60.0 \n",
            ([5.0, 50.0, 60.0], 0),
        ),
        ("2026-12-01,Food,Lunch,$5\n2026-12-01,Fun,Concert,$$50\n", ([5.0], 1)),
        ("2026-12-01,Food,Lunch,5\n2026-12-01,Food,Lunch,-6.5\n", ([5.0], 1)),
        ("2026-12-01,Food,Lunch,5\n2026-12-01,Food,Lunch,abc\n", ([5.0], 1)),
        ("2026-12-01,Food,Lunch,\n", ([], 1)),
        ("2026-12-01,,,$5\n", ([5.0], 0)),
        ("2026-12-01Food\n", ([], 1)),
        ('2026-12-01,"Food,Lunch",Lunch,5\n', ([5.0], 0)),
        ("", ([], 0)),
    ],
)
def test_load_csv_cmounts(tmp_path, content, expected):
    file = tmp_path / "data.csv"
    file.write_text(HEADER + content, encoding="utf-8")
    assert load_csv_amounts(file) == expected


def test_file_not_found_error(tmp_path: Path):
    missing = tmp_path / "nope.csv"
    with pytest.raises(
        FileNotFoundError, match=re.escape(f"File not found: {missing}")
    ):
        load_csv_amounts(missing)


def test_text_is_not_changed(tmp_path: Path):
    contents = (
        HEADER
        + "2026-12-01,Food,Lunch,$5\n2026-12-02,Fun,Concert,$50\n2026-12-03,Luxury,Watch, $60.0 \n"
    )

    file = tmp_path / "data.csv"
    file.write_text(contents, encoding="utf-8")
    load_csv_amounts(file)
    assert file.read_text(encoding="utf-8") == contents
