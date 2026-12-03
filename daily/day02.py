def letter_frequency(text: str) -> dict[str, int]:
    """Reads a text string and returns a dictionary of how many times each letter appears in the string."""

    letters: dict = {}
    for letter in text.casefold():
        if letter.isalpha():
            letters[letter] = letters.get(letter, 0) + 1
    return letters

