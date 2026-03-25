"""Test suite for Maze Solver."""

import sys
from utils import load_maze, find_position, format_path, get_neighbors
from solve import solve_maze, solve_maze_with_gates, solve_maze_with_portals


def test_find_start_end():
    """Phase 1 - Test 1: Verify start and end positions are found correctly."""
    maze = load_maze('data/maze2.txt')
    start = find_position(maze, 'S')
    end = find_position(maze, 'E')

    assert start is not None, "Start position not found"
    assert end is not None, "End position not found"
    # S is at row 0, col 0
    assert start == (0, 0), f"Expected start at (0,0), got {start}"
    # E is at row 6, col 7
    assert end == (6, 7), f"Expected end at (6,7), got {end}"
    print("  PASS: test_find_start_end")


def test_basic_neighbors():
    """Phase 1 - Test 2: Verify neighbor calculation works."""
    maze = load_maze('data/maze1.txt')
    # Cell (2,2) is open '.' — check neighbors
    neighbors = get_neighbors(maze, 2, 2)
    assert (2, 1) in neighbors, f"(2,1) should be a neighbor, got {neighbors}"
    assert (2, 3) in neighbors, f"(2,3) should be a neighbor, got {neighbors}"
    assert len(neighbors) >= 2, f"Should have at least 2 neighbors, got {len(neighbors)}"
    print("  PASS: test_basic_neighbors")


def test_solve_basic_maze():
    """Phase 1 - Test 3: Solve a basic square maze."""
    maze = load_maze('data/maze1.txt')
    path = solve_maze(maze)

    assert path is not None, "No path found for maze1 (should be solvable)"
    assert path[0] == (0, 0), f"Path should start at (0,0), got {path[0]}"
    assert path[-1] == (4, 4), f"Path should end at (4,4), got {path[-1]}"

    # Verify path is continuous
    for i in range(1, len(path)):
        r1, c1 = path[i - 1]
        r2, c2 = path[i]
        assert abs(r1 - r2) + abs(c1 - c2) == 1, \
            f"Path not continuous at step {i}: {path[i-1]} -> {path[i]}"

    print(f"  PASS: test_solve_basic_maze (path length: {len(path)})")


def test_solve_medium_maze():
    """Phase 1 - Test 4: Solve a larger non-square maze."""
    maze = load_maze('data/maze2.txt')
    path = solve_maze(maze)

    assert path is not None, "No path found for maze2 (should be solvable)"
    # Verify start and end positions
    assert path[0] == (0, 0), f"Path should start at (0,0), got {path[0]}"
    assert path[-1] == (6, 7), f"Path should end at (6,7), got {path[-1]}"

    # Verify all cells in path are valid
    for r, c in path:
        assert maze[r][c] != '#', f"Path goes through wall at ({r},{c})"

    print(f"  PASS: test_solve_medium_maze (path length: {len(path)})")


# ---- Phase 2 Tests ----

def test_gates_basic():
    """Phase 2 - Test 1: Maze with directional gates."""
    maze = load_maze('data/maze3_gates.txt')
    path = solve_maze_with_gates(maze)

    assert path is not None, "No path found for maze3_gates (should be solvable)"
    start = find_position(maze, 'S')
    end = find_position(maze, 'E')
    assert path[0] == start, f"Path should start at {start}"
    assert path[-1] == end, f"Path should end at {end}"

    # Verify gate constraints
    gate_map = {'>': 'right', '<': 'left', '^': 'up', 'v': 'down'}
    for i in range(1, len(path)):
        r, c = path[i]
        cell = maze[r][c]
        if cell in gate_map:
            pr, pc = path[i - 1]
            dr, dc = r - pr, c - pc
            actual_dir = None
            if dr == -1: actual_dir = 'up'
            elif dr == 1: actual_dir = 'down'
            elif dc == -1: actual_dir = 'left'
            elif dc == 1: actual_dir = 'right'
            assert actual_dir == gate_map[cell], \
                f"Entered gate '{cell}' at ({r},{c}) from wrong direction: {actual_dir}"

    print(f"  PASS: test_gates_basic (path length: {len(path)})")


def test_gates_blocked():
    """Phase 2 - Test 2: Verify gates block wrong-direction entry."""
    # Gate '<' can only be entered moving left — approaching from left means moving right
    maze = [
        list("S.<E"),
        list("...."),
    ]
    path = solve_maze_with_gates(maze)
    # Direct path S->.<->E requires entering '<' while moving right — blocked!
    # Must go around: S(0,0) -> (1,0) -> (1,1) -> (1,2) -> (1,3) -> (0,3)=E
    assert path is not None, "Should find alternate path around blocked gate"
    assert path[-1] == (0, 3), f"Path should reach E at (0,3)"
    # Verify we didn't go through the '<' tile from the wrong direction
    for i in range(1, len(path)):
        r, c = path[i]
        if r == 0 and c == 2:  # the '<' gate
            pr, pc = path[i-1]
            dc = c - pc
            assert dc == -1, "Should only enter '<' gate moving left"
    print("  PASS: test_gates_blocked")


# ---- Phase 3 Tests ----

def test_portals_basic():
    """Phase 3 - Test 1: Maze with portals."""
    maze = load_maze('data/maze4_portals.txt')
    path = solve_maze_with_portals(maze)

    assert path is not None, "No path found for maze4_portals (should be solvable)"
    start = find_position(maze, 'S')
    end = find_position(maze, 'E')
    assert path[0] == start, f"Path should start at {start}"
    assert path[-1] == end, f"Path should end at {end}"
    print(f"  PASS: test_portals_basic (path length: {len(path)})")


def test_portals_shortcut():
    """Phase 3 - Test 2: Portals provide a shortcut."""
    maze = [
        list("S.A#####"),
        list(".#######"),
        list(".#######"),
        list(".#######"),
        list(".....EA."),
    ]
    path = solve_maze_with_portals(maze)
    assert path is not None, "Should find path using portals"
    assert len(path) < 12, \
        f"Portal path should be short (< 12 steps), got {len(path)}"
    print(f"  PASS: test_portals_shortcut (path length: {len(path)})")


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

    phase1_tests = [test_find_start_end, test_basic_neighbors,
                    test_solve_basic_maze, test_solve_medium_maze]
    phase2_tests = [test_gates_basic, test_gates_blocked]
    phase3_tests = [test_portals_basic, test_portals_shortcut]

    total_passed = 0
    total_failed = 0

    if phase_filter is None or phase_filter == "Phase1":
        p, f = run_phase("Phase 1: Bug Fixing", phase1_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase2":
        p, f = run_phase("Phase 2: Directional Gates", phase2_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase3":
        p, f = run_phase("Phase 3: Portals", phase3_tests)
        total_passed += p
        total_failed += f

    print(f"\n{'='*50}")
    print(f"  TOTAL: {total_passed} passed, {total_failed} failed")
    print(f"{'='*50}")


if __name__ == '__main__':
    main()
