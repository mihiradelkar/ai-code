"""Utility functions for the Card Game."""


def load_board(filepath):
    """Load a board from a file. Returns a 2D list of integers."""
    board = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                row = line.split()
                row = [int(x) for x in row]
                board.append(row)
    return board


def print_board(board):
    """Pretty-print the board."""
    if not board:
        print("(empty board)")
        return
    col_width = 3
    rows = len(board)
    cols = len(board[0])

    # Header
    header = "   " + "".join(f" c{c} " for c in range(cols))
    print(header)
    print("   " + "-" * (cols * col_width + cols - 1))

    for r in range(rows):
        row_str = f"r{r}|"
        for c in range(cols):
            val = board[r][c]
            if val == 0:
                row_str += "  . "
            else:
                row_str += f"  {val} "
        print(row_str)


def get_board_dimensions(board):
    """Return (rows, cols) of the board."""
    if not board:
        return (0, 0)
    return (len(board), len(board[0]))


def is_valid_position(board, row, col):
    """Check if (row, col) is within bounds and contains a card (non-zero)."""
    rows, cols = get_board_dimensions(board)
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False
    return board[row][col] != 0


def is_valid_move(board, row, col, selected):
    """Check if selecting the card at (row, col) is a valid move.
    A move is valid if:
    - Position is within bounds
    - Cell contains a card (non-zero)
    - Card has not already been selected
    """
    if not is_valid_position(board, row, col):
        return False
    if (row, col) not in selected:
        return True
    return False


def get_all_cards(board):
    """Return a list of (row, col, value) for all non-zero cells."""
    cards = []
    rows, cols = get_board_dimensions(board)
    for r in range(rows):
        for c in range(cols):
            if board[r][c] != 0:
                cards.append((r, c, board[r][c]))
    return cards


def cells_are_collinear(cells):
    """Check if a list of (row, col) tuples are all in a straight line.
    Works for horizontal, vertical, and diagonal lines."""
    if len(cells) <= 1:
        return True
    if len(cells) == 2:
        return True

    r0, c0 = cells[0]
    r1, c1 = cells[1]
    dr = r1 - r0
    dc = c1 - c0

    for i in range(2, len(cells)):
        ri, ci = cells[i]
        # Check if cross product is zero (collinear test)
        if (ri - r0) * dc != (ci - c0) * dr:
            return False
    return True


def cells_are_adjacent(cell1, cell2):
    """Check if two cells are horizontally or vertically adjacent."""
    r1, c1 = cell1
    r2, c2 = cell2
    return abs(r1 - r2) + abs(c1 - c2) == 1


def cells_form_connected_group(cells):
    """Check if a group of cells forms a connected component.
    Each cell must be reachable from every other cell through adjacent cells."""
    if len(cells) <= 1:
        return True

    cell_set = set(cells)
    visited = set()
    stack = [cells[0]]
    visited.add(cells[0])

    while stack:
        current = stack.pop()
        r, c = current
        for nr, nc in [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]:
            if (nr, nc) in cell_set and (nr, nc) not in visited:
                visited.add((nr, nc))
                stack.append((nr, nc))

    return len(visited) == len(cell_set)
