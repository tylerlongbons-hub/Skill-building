def sort_by_length(words: list[str]) -> list[str]:
    """Sort the list by shortest length first and tie breakers go based on alphabetical order. Case is ignored."""

    return sorted(words, key=lambda word: (len(word), word.casefold()))

