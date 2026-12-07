def score_map(names: list[str], scores: list[int]) -> dict[str, int]:
    """Combine names and scores into a dictionary. Extra items get dropped (shorter list is what we use for length) and repeated names get later score"""

    return dict(zip(names, scores))
