"""Card Game - Main Entry Point.

Usage:
    python main.py data/board1.txt     # Analyze a board
"""

import sys
from utils import load_board, print_board, get_all_cards
from solve import find_line_sets, find_all_winning_sets, find_cluster_sets


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <board_file>")
        sys.exit(1)

    filepath = sys.argv[1]
    board = load_board(filepath)

    rows = len(board)
    cols = len(board[0]) if board else 0
    print(f"\nLoaded board from {filepath} ({rows}x{cols})")
    print("\nBoard:")
    print_board(board)

    # Phase 1: Line sets
    print("\n--- Phase 1: Straight-line sets summing to 15 ---")
    try:
        line_sets = find_line_sets(board)
        print(f"Found {len(line_sets)} line set(s):")
        for i, s in enumerate(line_sets):
            vals = [board[r][c] for r, c in s]
            print(f"  {i+1}. {s} => {vals} = {sum(vals)}")
    except Exception as e:
        print(f"Error: {e}")

    # Phase 2: All winning sets
    print("\n--- Phase 2: All winning sets (any collinear triple) ---")
    try:
        winning = find_all_winning_sets(board)
        print(f"Found {len(winning)} winning set(s):")
        for i, s in enumerate(winning):
            vals = [board[r][c] for r, c in s]
            print(f"  {i+1}. {s} => {vals} = {sum(vals)}")
    except NotImplementedError:
        print("(Not yet implemented)")
    except Exception as e:
        print(f"Error: {e}")

    # Phase 3: Cluster sets
    print("\n--- Phase 3: Contiguous cluster sets ---")
    try:
        clusters = find_cluster_sets(board)
        print(f"Found {len(clusters)} cluster set(s):")
        for i, s in enumerate(clusters):
            vals = [board[r][c] for r, c in s]
            print(f"  {i+1}. {s} => {vals} = {sum(vals)}")
    except NotImplementedError:
        print("(Not yet implemented)")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
