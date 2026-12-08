def parse_amount(text: str) -> float:
    """
    Strip surrounding whitespace and one leading $ and return a float.
    If it is not a number raise exepction
    Examples:
    - input $15.5 output 15.5
    - input 7 output 7.0
    """

    try:
        cleaned = text.strip().lstrip("$")
        num = float(cleaned)
    except ValueError as err:
        raise ValueError(f"Invalid amount: {text!r}") from err
    if num < 0:
        raise ValueError(f"Amount can't be negative: {text!r}")
    return num


def parse_all(items: list[str]) -> tuple[list[float], int]:
    """Calls parse_amount on each item in the list and reutrns the list of parses and the amount of bad parses"""

    good: list[float] = []
    skipped: int = 0
    for item in items:
        try:
            num = parse_amount(item)
        except ValueError:
            skipped += 1
        else:
            good.append(num)

    return (good, skipped)


print(parse_amount("1.3 "))
