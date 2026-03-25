"""Maze Solver - Main Entry Point.

Usage:
    python main.py data/maze1.txt          # Solve basic maze
    python main.py data/maze3_gates.txt    # Solve maze with gates
    python main.py data/maze4_portals.txt  # Solve maze with portals
"""

import sys
from utils import load_maze, find_position, format_path
from solve import solve_maze, solve_maze_with_gates, solve_maze_with_portals


def print_maze(maze, path=None):
    """Print the maze, optionally highlighting a path with '*'."""
    path_set = set(path) if path else set()
    for r in range(len(maze)):
        row_str = ""
        for c in range(len(maze[r])):
            if (r, c) in path_set and maze[r][c] not in ('S', 'E'):
                row_str += '*'
            else:
                row_str += maze[r][c]
        print(row_str)


def has_gates(maze):
    gate_chars = {'>', '<', '^', 'v'}
    return any(c in gate_chars for row in maze for c in row)


def has_portals(maze):
    return any(c.isalpha() and c.isupper() and c not in ('S', 'E')
               for row in maze for c in row)


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <maze_file>")
        sys.exit(1)

    filepath = sys.argv[1]
    maze = load_maze(filepath)

    print(f"\nLoaded maze from {filepath} ({len(maze)}x{len(maze[0])})")
    print("\nOriginal maze:")
    print_maze(maze)

    # Choose solver based on maze features
    if has_portals(maze):
        print("\nDetected portals — using portal solver...")
        path = solve_maze_with_portals(maze)
    elif has_gates(maze):
        print("\nDetected gates — using gate solver...")
        path = solve_maze_with_gates(maze)
    else:
        print("\nUsing basic solver...")
        path = solve_maze(maze)

    if path:
        print(f"\nPath found ({len(path)} steps):")
        print(format_path(path))
        print("\nMaze with path (*):")
        print_maze(maze, path)
    else:
        print("\nNo path found!")


if __name__ == '__main__':
    main()
