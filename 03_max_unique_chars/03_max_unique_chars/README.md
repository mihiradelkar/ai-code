# Maximize Unique Characters from Word List

## Problem Overview
Given a list of words and a **character budget**, find a subset of words that maximizes the number of **unique characters** used, without the total length of selected words exceeding the budget.

**Example:**
- Words: `["hello", "world", "fox"]`, Budget: `8`
- Selecting `["hello"]` → 4 unique chars (h, e, l, o), length 5 ✓
- Selecting `["fox", "hel"]` → 5 unique chars (f, o, x, h, e, l)... but "hel" isn't in the list
- Selecting `["world"]` → 5 unique chars (w, o, r, l, d), length 5 ✓
- Selecting `["fox", "world"]` → 8 unique chars, length 8 ✓ ← **best**

## File Structure
```
main.py       — Entry point (run solver on data files)
solve.py      — Solver functions (your main workspace)
utils.py      — Word list loading and scoring helpers (read carefully!)
test.py       — Test suite for all phases
data/         — Word lists of increasing size
```

---

## Phase 1: Bug Fixing (~10-15 min)
Run `python test.py Phase1` — **2 of 4 tests are failing.**

Read through `utils.py` and `solve.py` to find and fix the bugs. The bugs are minor logic errors in the utility functions.

**Tip:** Try to fix these WITHOUT the AI assistant.

---

## Phase 2: Core Solver (~20-30 min)
Implement `maximize_unique_chars()` in `solve.py`.

Given a word list and budget, find the subset of words that:
- Has total length ≤ budget
- Maximizes the count of unique characters across all selected words
- If tied, prefer fewer words (smaller subset)

Return a tuple: `(selected_words, unique_char_count)`

Run `python test.py Phase2` to verify.

---

## Phase 3: Optimization / Complexity Discussion (~10-15 min)
The Phase 2 solution works on small inputs but is too slow for large word lists.

Implement `maximize_unique_chars_optimized()` in `solve.py`.
- `data/words_large.txt` has 500+ words — your Phase 2 brute-force won't finish in time.
- Consider pruning, memoization, or greedy heuristics.
- Be prepared to discuss: What is the time complexity? Is this problem NP-hard? Why?

Run `python test.py Phase3` to verify (has a 5-second timeout).

---

## Running Tests
```
python test.py              # All phases
python test.py Phase1       # Bug fixing only
python test.py Phase2       # Core solver only
python test.py Phase3       # Optimization only
```
