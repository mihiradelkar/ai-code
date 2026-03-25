"""Word Substrings - Main Entry Point.

Usage:
    python main.py data/words_small.txt
    python main.py data/words_medium.txt
    python main.py data/words_large.txt
"""

import sys
from utils import load_words, is_substring
from solve import (
    find_containing_words, build_containment_graph,
    find_all_substring_pairs, longest_chain, find_pairs_with_trie
)


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <words_file>")
        sys.exit(1)

    filepath = sys.argv[1]
    words = load_words(filepath)

    print(f"\nLoaded {len(words)} words from {filepath}")
    print(f"Sample: {words[:10]}...")

    # Phase 1: Containment graph
    print(f"\n--- Containment Graph (Phase 1 helpers) ---")
    try:
        graph = build_containment_graph(words)
        edges = sum(len(v) for v in graph.values())
        print(f"Graph: {len(graph)} nodes, {edges} edges")
        # Show words with most substrings
        by_count = sorted(graph.items(), key=lambda x: len(x[1]), reverse=True)
        for word, contained in by_count[:5]:
            if contained:
                print(f"  '{word}' contains: {contained[:5]}{'...' if len(contained)>5 else ''}")
    except Exception as e:
        print(f"Error: {e}")

    # Phase 2: All pairs
    print(f"\n--- All Substring Pairs (Phase 2) ---")
    try:
        pairs = find_all_substring_pairs(words)
        print(f"Found {len(pairs)} pairs")
        for a, b in pairs[:10]:
            print(f"  '{a}' contains '{b}'")
        if len(pairs) > 10:
            print(f"  ... and {len(pairs)-10} more")
    except NotImplementedError:
        print("(Not yet implemented)")

    # Phase 2b: Longest chain
    print(f"\n--- Longest Chain (Phase 2) ---")
    try:
        chain, length = longest_chain(words)
        print(f"Length {length}: {' -> '.join(chain)}")
    except NotImplementedError:
        print("(Not yet implemented)")

    # Phase 3: Trie-based
    print(f"\n--- Trie-Based Pairs (Phase 3) ---")
    try:
        pairs = find_pairs_with_trie(words)
        print(f"Found {len(pairs)} pairs (using trie)")
    except NotImplementedError:
        print("(Not yet implemented)")


if __name__ == '__main__':
    main()
