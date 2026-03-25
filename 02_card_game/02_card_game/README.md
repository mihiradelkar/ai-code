# Card Game: Find Three Cards Summing to 15

## Problem Overview
Cards numbered 1–9 are dealt onto a grid. Players select cards attempting to collect sets of 3 that sum to exactly 15. Your task is to build the logic that identifies all valid winning sets on a given board.

**Rules:**
- The board is an NxN grid of integers (1–9) and `0` (empty slot).
- A **winning set** is 3 cards in a straight line (row, column, or diagonal) that sum to 15.
- Each card can only be used once per set, but may appear in multiple sets.

## File Structure
```
main.py       — Entry point (visualize board and solutions)
solve.py      — Solver functions (your main workspace)
utils.py      — Board loading and validation helpers (read carefully!)
test.py       — Test suite for all phases
data/         — Board files of increasing difficulty
```

---

## Phase 1: Bug Fixing (~10-15 min)
Run `python test.py Phase1` — **2 of 4 tests are failing.**

Read through `utils.py` and `solve.py` to find and fix the bugs. The bugs are minor logic errors in validation and board parsing.

**Tip:** Try to fix these WITHOUT the AI assistant.

---

## Phase 2: Find Winning Sets (~20-30 min)
Implement `find_all_winning_sets()` in `solve.py`.

Find all sets of exactly 3 cards in a straight line (row, column, or diagonal) that sum to 15. Return a list of sets, where each set is a list of 3 `(row, col)` tuples.

Run `python test.py Phase2` to verify.

---

## Phase 3: Contiguous Clusters (~10-15 min)
Implement `find_cluster_sets()` in `solve.py`.

Extend the search to find **any 3 connected cells** (not just straight lines) whose values sum to 15. Three cells are "connected" if each cell is horizontally or vertically adjacent to at least one other cell in the group (forming an L-shape, straight line, or bend).

Run `python test.py Phase3` to verify.

---

## Running Tests
```
python test.py              # All phases
python test.py Phase1       # Bug fixing only
python test.py Phase2       # Straight-line sets only
python test.py Phase3       # Contiguous clusters only
```
