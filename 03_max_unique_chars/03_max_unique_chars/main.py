"""Maximize Unique Characters - Main Entry Point.

Usage:
    python main.py data/words_small.txt 10
    python main.py data/words_medium.txt 20
    python main.py data/words_large.txt 30
"""

import sys
from utils import load_words, unique_chars_in_selection, total_length, word_efficiency
from solve import greedy_select, maximize_unique_chars, maximize_unique_chars_optimized


def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <words_file> <budget>")
        sys.exit(1)

    filepath = sys.argv[1]
    budget = int(sys.argv[2])
    words = load_words(filepath)

    print(f"\nLoaded {len(words)} words from {filepath}")
    print(f"Budget: {budget} characters")
    print(f"Total unique chars in all words: {len(unique_chars_in_selection(words))}")
    print(f"\nTop 10 words by efficiency:")
    sorted_words = sorted(words, key=word_efficiency, reverse=True)
    for w in sorted_words[:10]:
        eff = word_efficiency(w)
        print(f"  {w:20s}  len={len(w)}  unique={len(set(w))}  eff={eff:.3f}")

    # Greedy
    print(f"\n--- Greedy Selection ---")
    selected, count = greedy_select(words, budget)
    print(f"Selected {len(selected)} words: {selected}")
    print(f"Unique chars: {count}, Total length: {total_length(selected)}")

    # Phase 2: Optimal
    print(f"\n--- Optimal Selection (Phase 2) ---")
    try:
        selected, count = maximize_unique_chars(words, budget)
        print(f"Selected {len(selected)} words: {selected}")
        print(f"Unique chars: {count}, Total length: {total_length(selected)}")
    except NotImplementedError:
        print("(Not yet implemented)")

    # Phase 3: Optimized
    print(f"\n--- Optimized Selection (Phase 3) ---")
    try:
        selected, count = maximize_unique_chars_optimized(words, budget)
        print(f"Selected {len(selected)} words: {selected}")
        print(f"Unique chars: {count}, Total length: {total_length(selected)}")
    except NotImplementedError:
        print("(Not yet implemented)")


if __name__ == '__main__':
    main()
