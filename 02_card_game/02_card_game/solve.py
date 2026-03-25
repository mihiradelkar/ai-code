"""Card Game solving algorithms."""

from itertools import combinations
from utils import (
    get_board_dimensions, is_valid_position, get_all_cards,
    cells_are_collinear, cells_are_adjacent, cells_form_connected_group
)


def check_three_sum(board, positions):
    """Check if three positions on the board sum to 15.
    positions: list of 3 (row, col) tuples.
    Returns True if the sum equals 15, False otherwise.
    """
    if len(positions) != 3:
        return False
    total = 0
    for r, c in positions:
        total += board[r][c]
    return total == 15


def find_line_sets(board):
    """Phase 1 helper: Find all straight-line sets of 3 that sum to 15.
    Checks all rows, columns, and diagonals.
    Returns list of sets, each a list of 3 (row, col) tuples.
    """
    rows, cols = get_board_dimensions(board)
    results = []
    # 2 7 6
    # 9 5 1
    # 4 3 8
    # Check all rows (consecutive triples)
    for r in range(rows):
        for c in range(cols - 2):
            positions = [(r, c), (r, c+1), (r, c+2)]
            # if all(is_valid_position(board, pr, pc) for pr, pc in positions):
            if check_three_sum(board, positions):
                results.append(positions)

    # Check all columns (consecutive triples)
    for c in range(cols):
        for r in range(rows - 2):
            positions = [(r, c), (r+1, c), (r+2, c)]
            # if all(is_valid_position(board, pr, pc) for pr, pc in positions):
            if check_three_sum(board, positions):
                results.append(positions)

    # Check diagonals (top-left to bottom-right)
    for r in range(rows - 2):
        for c in range(cols - 2):
            positions = [(r, c), (r+1, c+1), (r+2, c+2)]
            # if all(is_valid_position(board, pr, pc) for pr, pc in positions):
            if check_three_sum(board, positions):
                results.append(positions)

    # Check diagonals (top-right to bottom-left)
    for r in range(rows - 2):
        for c in range(2, cols):
            positions = [(r, c), (r+1, c-1), (r+2, c-2)]
            # if all(is_valid_position(board, pr, pc) for pr, pc in positions):
            if check_three_sum(board, positions):
                results.append(positions)

    return results


def find_all_winning_sets(board):
    """Phase 2: Find ALL sets of 3 cards in a straight line that sum to 15.

    A valid set is:
    - Exactly 3 cards
    - All in a straight line (row, column, or diagonal — not necessarily consecutive)
    - Values sum to exactly 15
    - All positions contain non-zero values

    Returns a list of sets. Each set is a sorted list of 3 (row, col) tuples.
    The outer list should have no duplicates.
    """
    all_cards = get_all_cards(board)  # list of (r, c, value)
    rows, cols = get_board_dimensions(board)
    positions = [(r, c) for r, c, _ in all_cards]
    seen = set()
    results = []

    # for triple in combinations(positions, 3):
    #     if check_three_sum(board, triple):
    #         if cells_are_collinear(list(triple)):
    #             key = tuple(sorted(triple))
    #             if key not in seen:
    #                 seen.add(key)
    #                 results.append(sorted(triple))

    def check_line(positions):
        active = [(r, c) for r, c in positions if board[r][c] != 0]
        for triple in combinations(active, 3):
            if check_three_sum(board, triple):
                key = tuple(sorted(triple))
                if key not in seen:
                    seen.add(key)
                    results.append(sorted(triple))

    for r in range(rows):                                          # rows
        check_line([(r, c) for c in range(cols)])

    for c in range(cols):                                          # columns
        check_line([(r, c) for r in range(rows)])

    check_line([(i, i) for i in range(min(rows, cols))])           # diagonal ↘
    check_line([(i, cols-1-i) for i in range(min(rows, cols))])    # diagonal ↙

    return results

def find_cluster_sets(board):
    """Phase 3: Find all CONTIGUOUS clusters of 3 cards that sum to 15.

    A contiguous cluster is a group of 3 cells where:
    - Each cell is horizontally or vertically adjacent to at least one other cell
    - The group forms a connected component
    - This includes straight lines, L-shapes, and bends

    Returns a list of sets. Each set is a sorted list of 3 (row, col) tuples.
    The outer list should have no duplicates.
    """
    all_cards = get_all_cards(board)
    positions = [(r, c) for r, c, _ in all_cards]
    seen = set()
    results = []

    for triple in combinations(positions, 3):
        if check_three_sum(board, triple):
            if cells_form_connected_group(list(triple)):
                key = tuple(sorted(triple))
                if key not in seen:
                    seen.add(key)
                    results.append(sorted(triple))

    return results
