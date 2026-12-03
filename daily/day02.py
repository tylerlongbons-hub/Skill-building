def letter_frequency(text: str) -> dict[str, int]:
    """Reads a text string and returns a dictionary of how many times each letter appears in the string."""

    letters: dict = {}
    for letter in text.casefold():
        if letter.isalpha():
            if letters.get(letter) is None:
                letters[letter] = 1
            else:
                letters[letter] += 1

    return letters
