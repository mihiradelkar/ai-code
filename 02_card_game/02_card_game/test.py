"""Test suite for Card Game."""

import sys
from utils import load_board, is_valid_move, is_valid_position, get_all_cards
from solve import check_three_sum, find_line_sets, find_all_winning_sets, find_cluster_sets

# 2 7 6
# 9 5 1
# 4 3 8
def test_load_board():
    """Phase 1 - Test 1: Verify board loads correctly with integer values."""
    board = load_board('data/board1.txt')
    assert board is not None, "Board should not be None"
    assert len(board) == 3, f"Expected 3 rows, got {len(board)}"
    assert len(board[0]) == 3, f"Expected 3 cols, got {len(board[0])}"
    # Values should be integers
    assert board[0][0] == 2, f"Expected int 2 at (0,0), got {repr(board[0][0])}"
    assert board[1][1] == 5, f"Expected int 5 at (1,1), got {repr(board[1][1])}"
    assert isinstance(board[0][0], int), \
        f"Board values should be int, got {type(board[0][0])}"
    print("  PASS: test_load_board")


def test_valid_move():
    """Phase 1 - Test 2: Verify move validation logic."""
    board = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    selected = set()

    # Selecting an unselected card should be valid
    assert is_valid_move(board, 0, 0, selected) == True, \
        "Selecting unselected card (0,0) should be valid"

    # Selecting an already-selected card should be invalid
    selected.add((0, 0))
    assert is_valid_move(board, 0, 0, selected) == False, \
        "Re-selecting card (0,0) should be invalid"

    print("  PASS: test_valid_move")


def test_check_sum():
    """Phase 1 - Test 3: Verify three-card sum check."""
    board = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]

    # Row 0: 2 + 7 + 6 = 15 ✓
    assert check_three_sum(board, [(0,0), (0,1), (0,2)]) == True, \
        "Row 0 sums to 15"
    # Row 1: 9 + 5 + 1 = 15 ✓
    assert check_three_sum(board, [(1,0), (1,1), (1,2)]) == True, \
        "Row 1 sums to 15"
    # Random 3: 2 + 5 + 3 = 10 ✗
    assert check_three_sum(board, [(0,0), (1,1), (2,1)]) == False, \
        "2 + 5 + 3 = 10, not 15"

    print("  PASS: test_check_sum")


def test_find_lines_basic():
    """Phase 1 - Test 4: Find line sets in the classic 3x3 magic square."""
    board = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    results = find_line_sets(board)

    # The 3x3 magic square has 8 lines summing to 15:
    # 3 rows + 3 cols + 2 diagonals = 8
    assert len(results) == 8, \
        f"Classic magic square should have 8 line sets, got {len(results)}"
    print(f"  PASS: test_find_lines_basic (found {len(results)} sets)")


# ---- Phase 2 Tests ----

def test_winning_sets_magic_square():
    """Phase 2 - Test 1: All winning sets in the 3x3 magic square."""
    board = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    results = find_all_winning_sets(board)

    # In a 3x3 grid, "in a straight line" for 3 cells = row, col, or diag
    # Same 8 sets as find_line_sets for a 3x3
    assert len(results) >= 8, \
        f"Magic square should have at least 8 winning sets, got {len(results)}"

    # Verify no duplicates
    result_tuples = [tuple(sorted(s)) for s in results]
    assert len(result_tuples) == len(set(result_tuples)), \
        "Results should not contain duplicates"

    print(f"  PASS: test_winning_sets_magic_square ({len(results)} sets)")


def test_winning_sets_with_zeros():
    """Phase 2 - Test 2: Board with empty slots should be handled."""
    board = load_board('data/board2.txt')
    results = find_all_winning_sets(board)

    # Verify all returned sets sum to 15
    for s in results:
        total = sum(board[r][c] for r, c in s)
        assert total == 15, f"Set {s} sums to {total}, expected 15"

    # Verify no set uses a zero cell
    for s in results:
        for r, c in s:
            assert board[r][c] != 0, f"Set includes empty cell ({r},{c})"

    print(f"  PASS: test_winning_sets_with_zeros ({len(results)} sets)")


def test_winning_sets_larger_board():
    """Phase 2 - Test 3: Larger 5x5 board with non-consecutive lines."""
    board = load_board('data/board3.txt')
    results = find_all_winning_sets(board)

    assert len(results) > 0, "5x5 board should have winning sets"

    # All sets must be collinear
    from utils import cells_are_collinear
    for s in results:
        assert cells_are_collinear(s), f"Set {s} is not collinear"

    # All sets must sum to 15
    for s in results:
        total = sum(board[r][c] for r, c in s)
        assert total == 15, f"Set {s} sums to {total}"

    print(f"  PASS: test_winning_sets_larger_board ({len(results)} sets)")


# ---- Phase 3 Tests ----

def test_clusters_basic():
    """Phase 3 - Test 1: Find contiguous cluster sets."""
    board = [[5, 1, 9], [6, 8, 2], [4, 3, 7]]
    results = find_cluster_sets(board)

    assert len(results) > 0, "Should find cluster sets"

    # All clusters must sum to 15
    for s in results:
        total = sum(board[r][c] for r, c in s)
        assert total == 15, f"Cluster {s} sums to {total}"

    # All clusters must be connected
    from utils import cells_form_connected_group
    for s in results:
        assert cells_form_connected_group(s), f"Cluster {s} is not connected"

    # Clusters include L-shapes, so there should be more than just lines
    line_count = sum(1 for s in results if _is_line(s))
    cluster_count = len(results) - line_count
    assert cluster_count > 0, \
        "Should find non-line clusters (L-shapes, bends)"

    print(f"  PASS: test_clusters_basic ({len(results)} clusters, "
          f"{line_count} lines + {cluster_count} L-shapes)")


def test_clusters_vs_lines():
    """Phase 3 - Test 2: Cluster sets should be a superset of line sets."""
    board = [[5,1,9],[6,8,2],[4,3,7]]
    line_results = find_line_sets(board)
    cluster_results = find_cluster_sets(board)

    line_set = set(tuple(sorted(s)) for s in line_results)
    cluster_set = set(tuple(sorted(s)) for s in cluster_results)

    # Every line set should also appear in cluster results
    for ls in line_set:
        assert ls in cluster_set, \
            f"Line set {ls} missing from cluster results"

    # Clusters should have MORE results than just lines
    assert len(cluster_set) > len(line_set), \
        f"Clusters ({len(cluster_set)}) should exceed lines ({len(line_set)})"

    print(f"  PASS: test_clusters_vs_lines "
          f"(lines: {len(line_set)}, clusters: {len(cluster_set)})")


def _is_line(positions):
    """Helper: check if 3 positions form a straight line."""
    if len(positions) != 3:
        return False
    from utils import cells_are_collinear
    return cells_are_collinear(positions)


def run_phase(phase_name, tests):
    """Run a group of tests and report results."""
    print(f"\n{'='*50}")
    print(f"  {phase_name}")
    print(f"{'='*50}")
    passed = 0
    failed = 0
    for test_fn in tests:
        try:
            test_fn()
            passed += 1
        except NotImplementedError as e:
            print(f"  SKIP: {test_fn.__name__} - {e}")
        except Exception as e:
            print(f"  FAIL: {test_fn.__name__} - {e}")
            failed += 1
    print(f"\n  Results: {passed} passed, {failed} failed, "
          f"{len(tests) - passed - failed} skipped")
    return passed, failed


def main():
    phase_filter = sys.argv[1] if len(sys.argv) > 1 else None

    phase1_tests = [test_load_board, test_valid_move,
                    test_check_sum, test_find_lines_basic]
    phase2_tests = [test_winning_sets_magic_square,
                    test_winning_sets_with_zeros,
                    test_winning_sets_larger_board]
    phase3_tests = [test_clusters_basic, test_clusters_vs_lines]

    total_passed = 0
    total_failed = 0

    if phase_filter is None or phase_filter == "Phase1":
        p, f = run_phase("Phase 1: Bug Fixing", phase1_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase2":
        p, f = run_phase("Phase 2: Straight-Line Sets", phase2_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase3":
        p, f = run_phase("Phase 3: Contiguous Clusters", phase3_tests)
        total_passed += p
        total_failed += f

    print(f"\n{'='*50}")
    print(f"  TOTAL: {total_passed} passed, {total_failed} failed")
    print(f"{'='*50}")


if __name__ == '__main__':
    main()
