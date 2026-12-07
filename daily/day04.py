def score_map(names: list[str], scores: list[int]) -> dict[str, int]:
    """Combine names and scores into a dictionary"""

    return dict(zip(names, scores))


print(score_map([], []))
