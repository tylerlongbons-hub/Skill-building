import string


def word_counts(text: str) -> dict[str, int]:
    """Count how many times each word appears, ignore case and strip punctuation from start and end of each word"""
    words = {}
    for word in text.split():
        word = word.lower().strip(string.punctuation)
        if word == "":
            continue
        words[word] = words.get(word, 0) + 1
    return words


def top_words(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    """Return n most common words as (word, count) pairs, highest first, ties broken alphabetically. If n is bigger than length of words return all"""
    if len(counts) <= 0:
        raise ValueError("the word count is empty")
    if n >= len(counts):
        n = len(counts)
    if n <= 0:
        raise ValueError(f"n needs to be greater than 0. You gave {n}")
    top_words: list[tuple[str, int]] = []
    sorted_words = sorted(counts, key=lambda word: (-counts[word], word.casefold()))
    for index, word in enumerate(sorted_words[:n]):
        top_words.append((word, counts[word]))
    return top_words


def format_report(top: list[tuple[str, str]]) -> list[str]:
    """Turn the pairs into numbered lines starting at 1. Exmple output ("1. the: 5")"""
    report = []
    for (
        index,
        (word, count),
    ) in enumerate(top, start=1):
        report.append(f"{index}. {word}: {count}")
    return report


if __name__ == "__main__":
    # paragraph = "Tyler is so cool and so awesome! Kassie loves tyler even though he isn't awesome all the time. Tyler is going to be a great programmer!"
    paragraph = "Tyler is awesome. everyone likes tyler"
    word_counts = word_counts(paragraph)
    most_words = top_words(word_counts, 5)
    print(most_words)
    report = format_report(most_words)
    for item in report:
        print(item)
