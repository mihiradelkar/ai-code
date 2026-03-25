"""Word Substrings solver algorithms."""

from utils import (
    is_substring, find_substring_positions, Trie, TrieNode,
    build_suffix_trie, get_word_lengths
)


def find_containing_words(words, target):
    """Phase 1 helper: Find all words that contain target as a substring.
    Does not include target itself.
    Returns a list of words from the list that contain target."""
    results = []
    for word in words:
        if word == target:
            continue
        if is_substring(target, word):
            results.append(word)
    return results


def build_containment_graph(words):
    """Phase 1 helper: Build a directed graph of substring relationships.
    An edge from A -> B means A contains B as a substring.
    Returns a dict: {word: [list of words it contains]}."""
    graph = {}
    for word in words:
        graph[word] = []
        for other in words:
            if other == word:
                continue
            if is_substring(other, word):
                graph[word].append(other)
    return graph


def find_all_substring_pairs(words):
    """Phase 2: Find all (container, contained) pairs.

    For every pair of distinct words where one contains the other as a
    substring, return (container, contained).

    A word cannot be paired with itself.
    Each pair should appear exactly once.

    Args:
        words: List of unique strings

    Returns:
        List of tuples: [(container_word, contained_word), ...]
    """
    # TODO: Implement this function
    graph = {}
    for word in words:
        graph[word] = []
        for other in words:
            if other == word:
                continue
            if is_substring(other, word):
                graph[word].append(other)
    results = []
    for word, contained in graph.items():
        for c in contained:
            results.append((word, c))
    return results
    raise NotImplementedError("Phase 2: Implement find_all_substring_pairs")


def longest_chain(words):
    """Phase 2b: Find the longest chain of words where each contains the next.

    A chain is a sequence [w1, w2, w3, ...] where:
    - w1 contains w2 as a substring
    - w2 contains w3 as a substring
    - etc.
    - All words in the chain are distinct

    Args:
        words: List of unique strings

    Returns:
        Tuple: (chain_as_list, chain_length)
    """
    # TODO: Implement this function
    # graph = {}
    # for word in words:
    #     graph[word] = []
    #     for other in words:
    #         if other == word:
    #             continue
    #         if is_substring(other, word):
    #             graph[word].append(other)
    # # print(f"Graph: {graph}")
    # longest = []
    # for word in words:
    #     stack = [(word, [word])]
    #     while stack:
    #         current, path = stack.pop()
    #         # print(f"Word: {word} Visiting: {current}, path: {path}")
    #         if len(path) > len(longest):
    #             longest = path
    #         for neighbor in graph[current]:
    #             if neighbor not in path:
    #                 stack.append((neighbor, path + [neighbor]))
    # print(f"Longest chain: {longest}")
    # return longest, len(longest)

    words.sort(key=len)
    dp = {}  # word -> longest chain ending at this word

    for word in words:
        best = []
        for i in range(len(word)):
            predecessor = word[:i] + word[i+1:]
            if predecessor in dp and len(dp[predecessor]) > len(best):
                best = dp[predecessor]
        dp[word] = best + [word]

    longest = max(dp.values(), key=len)
    print(f"Longest chain: {longest}")
    return longest, len(longest)
    raise NotImplementedError("Phase 2: Implement longest_chain")


def find_pairs_with_trie(words):
    """Phase 3: Find all substring pairs using a trie for efficiency.

    Same output as find_all_substring_pairs(), but must handle 500+ words
    within 5 seconds.

    Strategy:
    - Build a trie from all words
    - For each word, scan through all positions in the word and walk the trie
      to find which other words appear as substrings
    - This avoids the O(n² * m) brute-force comparison

    Args:
        words: List of unique strings

    Returns:
        List of tuples: [(container_word, contained_word), ...]
    """
    # TODO: Implement this function

    words.sort(key=len)
    dp = {}  # word -> longest chain ending here

    for word in words:
        best = []
        for i in range(len(word)):
            predecessor = word[:i] + word[i+1:]
            if predecessor in dp and len(dp[predecessor]) > len(best):
                best = dp[predecessor]
        dp[word] = best + [word]
    print( max(dp.values(), key=len))
    return max(dp.values(), key=len)
    raise NotImplementedError("Phase 3: Implement find_pairs_with_trie")
