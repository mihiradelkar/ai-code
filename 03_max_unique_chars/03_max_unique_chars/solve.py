"""Maximize Unique Characters solver algorithms."""

from utils import (
    unique_chars, unique_chars_in_selection, total_length,
    is_within_budget, score_selection, word_efficiency,
    filter_words, remove_dominated_words, get_char_coverage
)


def greedy_select(words, budget):
    """Phase 1 helper: Greedy selection by word efficiency.
    Picks words one at a time, choosing the most 'efficient' word
    (highest unique-chars-per-length ratio) that still fits the budget.
    
    Returns (selected_words, unique_char_count).
    """
    remaining = preprocess_words(words, budget)
    selected = []
    used_budget = 0

    while remaining:
        # Sort by efficiency (highest first)
        remaining.sort(key=word_efficiency, reverse=True)

        picked = False
        for i, word in enumerate(remaining):
            if used_budget + len(word) <= budget:
                selected.append(word)
                used_budget += len(word)
                remaining.pop(i)
                picked = True
                break

        if not picked:
            break

    unique_count = len(unique_chars_in_selection(selected))
    return (selected, unique_count)


def preprocess_words(words, budget):
    """Phase 1 helper: Preprocess word list before solving.
    - Remove words longer than budget
    - Remove dominated words
    Returns filtered word list.
    """
    # Filter out words that exceed budget on their own
    filtered = filter_words(words, min_length=1, max_length=budget)
    # Remove dominated words to shrink search space
    # print(f"Preprocessing: {len(words)} : {words}")
    filtered = remove_dominated_words(filtered)
    # print(f"Preprocessing: {len(filtered)} : {filtered}")
    return filtered


def maximize_unique_chars(words, budget):
    """Phase 2: Find the subset of words maximizing unique characters.

    Given a word list and character budget, find the subset where:
    - Total length of selected words <= budget
    - Number of unique characters across all selected words is maximized
    - If tied on unique chars, prefer fewer words

    Args:
        words: List of strings
        budget: Maximum total character count allowed

    Returns:
        Tuple of (selected_words: list, unique_char_count: int)
    """
    words = preprocess_words(words, budget)
    n = len(words)

    # Precompute char sets for each word to avoid repeated set() calls
    word_chars = [frozenset(w) for w in words]

    best_count = [0]
    best_selection = [[]]

    def backtrack(i, selected, chars, used):
        count = len(chars)
        # Update best: more unique chars wins; ties broken by fewer words
        if count > best_count[0] or (count == best_count[0] and len(selected) < len(best_selection[0])):
            best_count[0] = count
            best_selection[0] = list(selected)

        if i == n:
            return

        # Upper bound: current chars + all new chars from remaining words
        potential = chars.copy()
        for j in range(i, n):
            potential |= word_chars[j]
        if len(potential) <= best_count[0]:
            return  # Can't beat current best even with all remaining words

        for j in range(i, n):
            word = words[j]
            if used + len(word) <= budget:
                backtrack(j + 1, selected + [word], chars | word_chars[j], used + len(word))

    backtrack(0, [], frozenset(), 0)
    return (best_selection[0], best_count[0])


def maximize_unique_chars_optimized(words, budget):
    """Phase 3: Optimized version for large word lists.

    Same goal as Phase 2, but must handle 500+ words within 5 seconds.
    
    Consider:
    - Preprocessing to remove dominated/redundant words
    - Bitmask DP on unique character sets (only 26 possible chars)
    - Greedy with intelligent pruning
    - Branch and bound

    Discussion points:
    - What is the time complexity of your Phase 2 solution?
    - Is this problem NP-hard? (Yes — it reduces to Maximum Coverage)
    - What trade-offs does your optimization make?

    Args:
        words: List of strings
        budget: Maximum total character count allowed

    Returns:
        Tuple of (selected_words: list, unique_char_count: int)
    """
    # TODO: Implement this function
        # ── Layer 1: Preprocessing ─────────────────────────────────────
    words = preprocess_words(words, budget)  # removes dominated + over-budget

    # Deduplicate by charset — same chars, keep shortest word only
    by_charset = {}
    for w in words:
        key = frozenset(w)
        if key not in by_charset or len(w) < len(by_charset[key]):
            by_charset[key] = w
    words = list(by_charset.values())

    n = len(words)
    word_chars = [frozenset(w) for w in words]

    # Sort by efficiency descending — finds good solutions early → better pruning
    order = sorted(range(n), key=lambda i: word_efficiency(words[i]), reverse=True)
    words = [words[i] for i in order]
    word_chars = [word_chars[i] for i in order]

    # ── Layer 2: Greedy lower bound ────────────────────────────────
    best_selection, best_count = greedy_select(words, budget)
    best_count = [best_count]
    best_selection = [best_selection]

    # ── Layer 3: Branch & Bound ────────────────────────────────────
    # Precompute suffix char unions for upper bound at each depth
    suffix_union = [frozenset()] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix_union[i] = suffix_union[i + 1] | word_chars[i]

    def backtrack(i, selected, chars, used):
        count = len(chars)
        if count > best_count[0] or (
            count == best_count[0] and len(selected) < len(best_selection[0])
        ):
            best_count[0] = count
            best_selection[0] = list(selected)

        if i == n:
            return

        # Upper bound: current chars + ALL remaining chars
        if len(chars | suffix_union[i]) <= best_count[0]:
            return  # can't beat best even taking everything remaining

        for j in range(i, n):
            if used + len(words[j]) <= budget:
                backtrack(
                    j + 1,
                    selected + [words[j]],
                    chars | word_chars[j],
                    used + len(words[j])
                )

    backtrack(0, [], frozenset(), 0)
    return (best_selection[0], best_count[0])
    raise NotImplementedError("Phase 3: Implement maximize_unique_chars_optimized")
