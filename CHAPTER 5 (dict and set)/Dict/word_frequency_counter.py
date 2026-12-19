# ==============================================================================
# Practical Dictionary Use: Word Frequency Counter & Text Analyzer
# Topic: Counting, Sorting, and Grouping Data with Dictionaries
# ==============================================================================
# Counting occurrences is one of the most common real-world uses of dictionaries
# (used in search engines, log analysis, spam filters, and NLP).

import string


def clean_and_split(text):
    """Lowercase text, strip punctuation, and split it into a list of words."""
    # str.maketrans("", "", string.punctuation) builds a table that deletes punctuation
    translator = str.maketrans("", "", string.punctuation)
    cleaned_text = text.lower().translate(translator)
    return cleaned_text.split()


def count_word_frequency(text):
    """Return a dictionary mapping each word to the number of times it appears."""
    words = clean_and_split(text)
    word_counts = {}

    for word in words:
        # .get(word, 0) returns the current count, or 0 if seeing the word for the first time
        word_counts[word] = word_counts.get(word, 0) + 1

    return word_counts


def group_words_by_length(words):
    """Group unique words into a dictionary where keys are word lengths."""
    groups = {}

    for word in set(words):
        length = len(word)
        # .setdefault(length, []) ensures a list exists for that length before appending
        groups.setdefault(length, []).append(word)

    # Sort the words alphabetically inside each length group
    for length in groups:
        groups[length].sort()

    return dict(sorted(groups.items()))


def top_n_words(word_counts, n=5):
    """Return the top N most frequent (word, count) pairs sorted from highest to lowest."""
    # Sort dictionary items by value (item[1]) in descending order
    sorted_items = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)
    return sorted_items[:n]


def count_vowels(text):
    """Count how many times each vowel appears in the text."""
    # Pre-initialize dictionary with all vowels set to 0
    vowel_counts = {v: 0 for v in "aeiou"}

    for char in text.lower():
        if char in vowel_counts:
            vowel_counts[char] += 1

    return vowel_counts


if __name__ == "__main__":
    sample_paragraph = (
        "Python dictionaries are fast, flexible, and fun! "
        "With Python dictionaries, you can count words, group data, "
        "and build fast lookup tables. Dictionaries make Python powerful."
    )

    # 1. Word frequency analysis
    frequencies = count_word_frequency(sample_paragraph)
    print("=== Word Frequencies ===")
    for word, count in frequencies.items():
        print(f"  {word:<15}: {count}")

    # 2. Top 5 most common words
    print("\n=== Top 5 Most Frequent Words ===")
    for rank, (word, count) in enumerate(top_n_words(frequencies, n=5), start=1):
        print(f"  {rank}. {word} ({count} times)")

    # 3. Grouping unique words by length
    words_list = clean_and_split(sample_paragraph)
    grouped = group_words_by_length(words_list)
    print("\n=== Words Grouped by Length ===")
    for length, word_group in grouped.items():
        print(f"  {length} letters: {', '.join(word_group)}")

    # 4. Vowel frequency breakdown
    print("\n=== Vowel Counts ===")
    for vowel, count in count_vowels(sample_paragraph).items():
        print(f"  '{vowel}': {count}")
