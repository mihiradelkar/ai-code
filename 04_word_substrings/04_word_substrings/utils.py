"""Utility functions for Word Substrings problem."""


def load_words(filepath):
    """Load a word list from a file. Returns a list of unique lowercase strings."""
    words = set()
    with open(filepath, 'r') as f:
        for line in f:
            word = line.strip().lower()
            if word:
                words.add(word)
    return sorted(words)


def is_substring(needle, haystack):
    """Check if needle is a substring of haystack.
    Returns True if needle appears anywhere inside haystack."""
    if len(needle) == 0:
        return True
    if len(needle) > len(haystack):
        return False
    # BUG: off-by-one — range should go up to len(haystack) - len(needle) + 1
    for i in range(len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            return True
    return False


def find_substring_positions(needle, haystack):
    """Find all starting positions where needle appears in haystack."""
    positions = []
    if len(needle) == 0 or len(needle) > len(haystack):
        return positions
    for i in range(len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            positions.append(i)
    return positions


class TrieNode:
    """A node in a trie (prefix tree)."""
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.words = []  # words that end at this node


class Trie:
    """A trie for efficient string matching."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, label=None):
        """Insert a word into the trie.
        label: optional tag stored at the terminal node (defaults to word itself)."""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.words.append(label if label is not None else word)

    def search(self, word):
        """Check if an exact word exists in the trie."""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def starts_with(self, prefix):
        """Check if any word in the trie starts with the given prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def find_all_matches_in_text(self, text):
        """Find all trie words that appear as substrings in text.
        Returns a set of matched words."""
        matches = set()
        for i in range(len(text)):
            node = self.root
            for j in range(i, len(text)):
                char = text[j]
                if char not in node.children:
                    break
                node = node.children[char]
                if node.is_end:
                    for w in node.words:
                        matches.add(w)
        return matches


def build_suffix_trie(words):
    """Build a trie from all suffixes of all words.
    Each suffix is tagged with its original word.

    For word "cat":
      Insert "cat" (tagged "cat")
      Insert "at" (tagged "cat")
      Insert "t" (tagged "cat")
    """
    trie = Trie()
    for word in words:
        for i in range(len(word)):
            suffix = word[i:]
            # BUG: tags suffix with the suffix itself instead of the original word
            trie.insert(suffix, word)
    return trie


def get_word_lengths(words):
    """Return a dict mapping word length to list of words of that length."""
    by_length = {}
    for word in words:
        length = len(word)
        if length not in by_length:
            by_length[length] = []
        by_length[length].append(word)
    return by_length
