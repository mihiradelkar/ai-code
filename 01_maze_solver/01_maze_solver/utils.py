"""Utility functions for the Maze Solver."""


def load_maze(filepath):
    """Load a maze from a file. Returns a 2D list of characters."""
    maze = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                maze.append(list(line))
    return maze


def find_position(maze, char):
    """Find the (row, col) position of a character in the maze."""
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if maze[r][c] == char:
                # BUG: row and column are swapped in the return value
                return (r, c)
    return None


def get_neighbors(maze, row, col):
    """Get valid neighboring positions (up, down, left, right).
    Returns list of (row, col) tuples for open cells."""
    rows = len(maze)
    cols = len(maze[0])
    neighbors = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in directions:
        nr, nc = row + dr, col + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if maze[nr][nc] != '#':
                neighbors.append((nr, nc))
    return neighbors


def format_path(path):
    """Format a path as a human-readable string.
    Path is a list of (row, col) tuples."""
    if not path:
        return "No path found"
    steps = []
    for i in range(len(path)):
        r, c = path[i]
        steps.append(f"({r},{c})")
    return " -> ".join(steps)


def is_valid_cell(maze, row, col):
    """Check if a cell is within bounds and not a wall."""
    if row < 0 or row >= len(maze):
        return False
    if col < 0 or col >= len(maze[0]):
        return False
    return maze[row][col] != '#'


def get_direction(from_pos, to_pos):
    """Get the direction of movement from one position to another.
    Returns one of: 'up', 'down', 'left', 'right', or None."""
    dr = to_pos[0] - from_pos[0]
    dc = to_pos[1] - from_pos[1]
    if dr == -1 and dc == 0:
        return 'up'
    elif dr == 1 and dc == 0:
        return 'down'
    elif dr == 0 and dc == -1:
        return 'left'
    elif dr == 0 and dc == 1:
        return 'right'
    return None


def find_all_positions(maze, char):
    """Find all positions of a given character in the maze.
    Returns a list of (row, col) tuples."""
    positions = []
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if maze[r][c] == char:
                positions.append((r, c))
    return positions
