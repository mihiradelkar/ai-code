# Maze Solver with Path Printing

## Problem Overview
You are given a maze represented as a 2D grid of characters. Navigate from **S** (start) to **E** (end) and return the path taken.

**Cell types:**
- `S` = Start position
- `E` = End position
- `.` = Open path
- `#` = Wall (impassable)
- `>`, `<`, `^`, `v` = Directional gates (Phase 2)
- `A`–`Z` = Portal pairs (Phase 3)

## File Structure
```
main.py       — Entry point (run mazes manually)
solve.py      — Solver functions (your main workspace)
utils.py      — Helper utilities (read carefully!)
test.py       — Test suite for all phases
data/         — Maze files of increasing difficulty
```

---

## Phase 1: Bug Fixing (~10-15 min)
Run `python test.py Phase1` — **2 of 4 tests are failing.**

Read through `utils.py` and `solve.py` to find and fix the bugs. The bugs are minor logic errors, not algorithmic issues.

**Tip:** Try to fix these WITHOUT the AI assistant — it sends a strong competence signal.

---

## Phase 2: Directional Gates (~20-30 min)
Implement `solve_maze_with_gates()` in `solve.py`.

A gate tile can only be entered if the agent is moving in that gate's direction:
- `>` — enter only when moving **right**
- `<` — enter only when moving **left**
- `^` — enter only when moving **up**
- `v` — enter only when moving **down**

Return the shortest path from S to E as a list of `(row, col)` tuples.

Run `python test.py Phase2` to verify.

---

## Phase 3: Portal Extension (~10-15 min)
Implement `solve_maze_with_portals()` in `solve.py`.

Portals are uppercase letter pairs (e.g., two `A` tiles). Stepping onto a portal teleports you to its matching tile. Teleportation costs 1 step. Gates from Phase 2 still apply.

Run `python test.py Phase3` to verify.

---

## Running Tests
```
python test.py              # All phases
python test.py Phase1       # Bug fixing only
python test.py Phase2       # Gates only
python test.py Phase3       # Portals only
```
