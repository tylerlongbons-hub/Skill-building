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
    if n <= 0:
        raise ValueError(f"n needs to be greater than 0. You gave {n}")

    sorted_words = sorted(counts, key=lambda word: (-counts[word], word.casefold()))
    return [(word, counts[word]) for word in sorted_words[:n]]


def format_report(top: list[tuple[str, int]]) -> list[str]:
    """Turn the pairs into numbered lines starting at 1. Example output ("1. the: 5")"""
    report = []
    for index, (word, count) in enumerate(top, start=1):
        report.append(f"{index}. {word}: {count}")
    return report


def main() -> None:
    """Take in a paragraph of text, find the top words and print them in a nice formatted report."""
    paragraph = "Tyler is so cool and so awesome! Kassie loves tyler and he loves her. Tyler is going to be a great programmer!"
    words = word_counts(paragraph)
    most_words = top_words(words, 5)
    report = format_report(most_words)
    for item in report:
        print(item)


if __name__ == "__main__":
    main()
