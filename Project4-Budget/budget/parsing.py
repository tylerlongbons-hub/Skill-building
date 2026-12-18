def parse_amount(text: str) -> float:
    """
    Strip surrounding whitespace and one leading $ and return a float.
    If it is not a number raise exception
    """

    cleaned = text.strip().removeprefix("$")
    try:
        num = float(cleaned)
    except ValueError as err:
        raise ValueError(f"Invalid amount: {text!r}") from err
    if num < 0:
        raise ValueError(f"Amount can't be negative: {text!r}")
    return num
