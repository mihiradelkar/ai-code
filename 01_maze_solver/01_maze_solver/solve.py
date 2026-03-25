"""Maze solving algorithms."""

from collections import deque
from utils import get_neighbors, find_position, is_valid_cell, get_direction, find_all_positions


def solve_maze(maze):
    """Phase 1: Basic BFS maze solver.
    Find the shortest path from 'S' to 'E'.
    Returns a list of (row, col) tuples representing the path, or None if no path exists.
    """
    start = find_position(maze, 'S')
    end = find_position(maze, 'E')

    if start is None or end is None:
        return []

    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        row, col = queue.popleft()

        if (row, col) == end:
            path = []
            cur = end
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            # print(parent)
            return path[::-1]

        for nr, nc in get_neighbors(maze, row, col):
            if (nr, nc) not in visited:
                visited.add((nr, nc))
                parent[(nr, nc)] = (row, col)
                queue.append((nr, nc))

    return []
    # start = find_position(maze, 'S')
    # end = find_position(maze, 'E')

    # if start is None or end is None:
    #     return None

    # queue = deque()
    # queue.append((start, [start]))
    # visited = set([start])
    
    # while queue:
    #     (row, col), path = queue.popleft()

    #     if (row, col) == end:
    #         return path

    #     for nr, nc in get_neighbors(maze, row, col):
    #         if (nr, nc) not in visited:
    #             visited.add((nr, nc))
    #             new_path = path + [(nr, nc)]
    #             queue.append(((nr, nc), new_path))

    # return None


def solve_maze_with_gates(maze):
    """Phase 2: BFS maze solver with directional gates.

    Directional gates: '>', '<', '^', 'v'
    A gate tile can only be entered if the agent is moving in that gate's direction.
    - '>' can only be entered when moving RIGHT (0, +1)
    - '<' can only be entered when moving LEFT (0, -1)
    - '^' can only be entered when moving UP (-1, 0)
    - 'v' can only be entered when moving DOWN (+1, 0)

    Returns the shortest path from 'S' to 'E', or None if no path exists.
    """
    # gate_map = {'>': 'right', '<': 'left', '^': 'up', 'v': 'down'}

    # start = find_position(maze, 'S')
    # end = find_position(maze, 'E')

    # if start is None or end is None:
    #     return None

    # queue = deque()
    # queue.append((start, [start]))
    # visited = set([start])

    # while queue:
    #     (row, col), path = queue.popleft()

    #     if (row, col) == end:
    #         return path

    #     for nr, nc in get_neighbors(maze, row, col):
    #         if (nr, nc) not in visited:
    #             cell = maze[nr][nc]
    #             if cell in gate_map:
    #                 direction = get_direction((row, col), (nr, nc))
    #                 if direction != gate_map[cell]:
    #                     continue
    #             visited.add((nr, nc))
    #             queue.append(((nr, nc), path + [(nr, nc)]))
    
    gate_map = {'>': (0, 1), '<': (0, -1), '^': (-1, 0), 'v': (1, 0)}

    start = find_position(maze, 'S')
    end = find_position(maze, 'E')

    if start is None or end is None:
        return []

    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        row, col = queue.popleft()

        if (row, col) == end:
            path = []
            cur = end
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]

        for nr, nc in get_neighbors(maze, row, col):
            if (nr, nc) not in visited:
                cell = maze[nr][nc]
                if cell in gate_map:
                    dr, dc = gate_map[cell]
                    if (nr - row, nc - col) != (dr, dc):
                        continue
                visited.add((nr, nc))
                parent[(nr, nc)] = (row, col)
                queue.append((nr, nc))

    return []

def solve_maze_with_portals(maze):
    """Phase 3: BFS maze solver with directional gates AND portals.

    Portals: Uppercase letters 'A'-'Z' appear in pairs.
    Stepping onto a portal tile teleports the agent to the matching portal.
    Teleportation costs 1 step. After teleporting, the agent can move normally.

    Gates still apply from Phase 2.

    Returns the shortest path from 'S' to 'E', or None if no path exists.
    The path should include the teleport destination (but not show the teleport as a regular move).
    """
    gate_map = {'>': 'right', '<': 'left', '^': 'up', 'v': 'down'}

    # Build portal map in a single pass
    seen = {}
    portals = {}
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            ch = maze[r][c]
            if ch.isupper() and ch not in ('S', 'E'):
                if ch in seen:
                    portals[seen[ch]] = (r, c)
                    portals[(r, c)] = seen[ch]
                else:
                    seen[ch] = (r, c)

    start = find_position(maze, 'S')
    end = find_position(maze, 'E')

    if start is None or end is None:
        return None

    queue = deque()
    queue.append((start, [start]))
    visited = set([start])

    while queue:
        (row, col), path = queue.popleft()

        if (row, col) == end:
            return path

        for nr, nc in get_neighbors(maze, row, col):
            cell = maze[nr][nc]

            # Gate check
            if cell in gate_map:
                direction = get_direction((row, col), (nr, nc))
                if direction != gate_map[cell]:
                    continue

            # Portal check: teleport to partner
            dest = portals.get((nr, nc), (nr, nc))

            if dest not in visited:
                visited.add(dest)
                queue.append((dest, path + [(nr, nc), dest] if dest != (nr, nc) else path + [(nr, nc)]))
