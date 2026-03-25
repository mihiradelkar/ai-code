# Find Words Containing Other Words as Substrings

## Problem Overview
Given a list of words, find all pairs where one word contains another word as a **substring**. Then, find the maximum chain of words where each word contains the next as a substring.

**Example:**
- Words: `["cat", "concatenate", "ate", "at"]`
- "concatenate" contains "cat", "ate", "at"
- "cat" contains "at"
- "ate" contains "at"
- Longest chain: "concatenate" → "cat" → "at" (length 3)

## File Structure
```
main.py       — Entry point (run analysis on word lists)
solve.py      — Solver functions (your main workspace)
utils.py      — String matching and trie helpers (read carefully!)
test.py       — Test suite for all phases
data/         — Word lists of increasing size
```

---

## Phase 1: Bug Fixing (~10-15 min)
Run `python test.py Phase1` — **2 of 4 tests are failing.**

Read through `utils.py` and `solve.py` to find and fix the bugs. The bugs are minor logic errors in string matching and trie construction.

**Tip:** Try to fix these WITHOUT the AI assistant.

---

## Phase 2: Find All Substring Pairs (~20-30 min)
Implement `find_all_substring_pairs()` in `solve.py`.

For every pair of distinct words (w1, w2) where w1 contains w2 as a substring, return the pair. Then implement `longest_chain()` to find the longest chain where each word contains the next as a substring.

Run `python test.py Phase2` to verify.

---

## Phase 3: Trie-Based Optimization (~10-15 min)
Implement `find_pairs_with_trie()` in `solve.py`.

The brute-force O(n² × m) approach is too slow for large word lists. Build a **trie** from the word list and use it to efficiently find all substring relationships.

Hint: Insert all suffixes of each word into the trie, marking which original word each suffix belongs to. Then search the trie with each word to find matches.

Run `python test.py Phase3` to verify (has a 5-second timeout).

---

## Running Tests
```
python test.py              # All phases
python test.py Phase1       # Bug fixing only
python test.py Phase2       # Substring pairs only
python test.py Phase3       # Trie optimization only
```
