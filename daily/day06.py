from pathlib import Path
from day05 import parse_all


def read_amounts_file(path: Path) -> tuple[list[float], int]:
    """Read file, parse it into a list that we pass into parse_all from day05 and then return the (good_amounts, skipped_count)"""

    try:
        lines = [
            line
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {path}") from exc

    return parse_all(lines)
