"""Utility functions for Maximize Unique Characters."""


def load_words(filepath):
    """Load a word list from a file. Returns a list of lowercase strings."""
    words = []
    with open(filepath, 'r') as f:
        for line in f:
            word = line.strip().lower()
            if word:
                words.append(word)
    return words


def unique_chars(word):
    """Return the set of unique characters in a single word."""
    return set(word)


def unique_chars_in_selection(words):
    """Return the set of unique characters across a list of words."""
    chars = set()
    for word in words:
        chars.update(set(word))
    return chars


def total_length(words):
    """Return the total character count of a list of words."""
    return sum(len(w) for w in words)


def is_within_budget(words, budget):
    """Check if the total length of selected words is within the budget."""
    return total_length(words) <= budget


def score_selection(words):
    """Score a selection of words by the number of unique characters.
    Returns (unique_count, total_length)."""
    chars = unique_chars_in_selection(words)
    return (len(chars), total_length(words))


def word_efficiency(word):
    """Calculate the 'efficiency' of a word: unique chars per character.
    Higher is better — words with many unique characters relative to length."""
    if len(word) == 0:
        return 0.0
    return len(set(word)) / len(word)


def filter_words(words, min_length=1, max_length=None):
    """Filter words by length constraints."""
    result = []
    for word in words:
        if len(word) < min_length:
            continue
        if max_length is not None and len(word) > max_length:
            continue
        result.append(word)
    return result


def remove_dominated_words(words):
    """Remove words whose character set is a strict subset of another
    word that is the same length or shorter.
    This is a useful preprocessing step to reduce the search space."""
    # hi
    # hiya
    to_keep = []
    for i, w1 in enumerate(words):
        dominated = False
        s1 = set(w1)
        for j, w2 in enumerate(words):
            if i == j:
                continue
            s2 = set(w2)
            if s1 < s2 and len(w2) <= len(w1):
                dominated = True
                break
        if not dominated:
            to_keep.append(w1)
    return to_keep


def get_char_coverage(words):
    """Return a dict mapping each character to the list of words containing it."""
    coverage = {}
    for word in words:
        for ch in set(word):
            if ch not in coverage:
                coverage[ch] = []
            coverage[ch].append(word)
    return coverage
