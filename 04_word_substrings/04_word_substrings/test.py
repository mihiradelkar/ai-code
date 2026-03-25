"""Test suite for Word Substrings."""

import sys
import signal
from utils import load_words, is_substring, Trie, build_suffix_trie
from solve import (
    find_containing_words, build_containment_graph,
    find_all_substring_pairs, longest_chain, find_pairs_with_trie
)


def test_is_substring():
    """Phase 1 - Test 1: Verify substring detection including edge cases."""
    assert is_substring("cat", "concatenate") == True, \
        "'cat' should be a substring of 'concatenate'"
    assert is_substring("xyz", "concatenate") == False, \
        "'xyz' should NOT be a substring of 'concatenate'"
    # Substring at the beginning — works fine
    assert is_substring("con", "concatenate") == True, \
        "'con' should be a substring of 'concatenate'"
    # Substring at the very END of the word — this is the edge case
    assert is_substring("ate", "late") == True, \
        "'ate' should be a substring of 'late'"
    # Exact match
    assert is_substring("cat", "cat") == True, \
        "'cat' should be a substring of 'cat'"
    print("  PASS: test_is_substring")


def test_suffix_trie():
    """Phase 1 - Test 2: Verify suffix trie tags original words correctly."""
    words = ["cat", "ate"]
    trie = build_suffix_trie(words)

    # Walking to "at" — this is a suffix of "cat"
    node = trie.root
    for ch in "at":
        assert ch in node.children, f"Trie should contain path for 'at'"
        node = node.children[ch]

    assert node.is_end == True, "'at' should be a terminal node"
    # Should be tagged with the ORIGINAL word "cat", not the suffix "at"
    assert "cat" in node.words, \
        f"'at' node should be tagged with 'cat', got {node.words}"
    print("  PASS: test_suffix_trie")


def test_find_containing():
    """Phase 1 - Test 3: Find words containing a target."""
    # Use words where the target appears NOT at the very end, so the
    # is_substring off-by-one doesn't affect this test
    words = ["there", "here", "the", "other", "thermometer"]
    result = find_containing_words(words, "her")

    # "her" in "there": pos 1 (t-h-e-r-e), len=5, range(5-3)=range(2)=[0,1] -> found at 1 ✓
    # "her" in "here": pos 0, found immediately ✓
    # "her" in "other": pos 2 (o-t-h-e-r), len=5, range(5-3)=range(2)=[0,1] -> NOT found (pos 2 missed!)
    # Hmm, actually "other" would fail too. Let me pick better words.
    # "her" in "thermometer": pos 1 (t-h-e-r-m...), len=11, range(11-3)=range(8) -> found at 1 ✓

    assert "there" in result, "'there' contains 'her'"
    assert "here" in result, "'here' contains 'her'"
    assert "thermometer" in result, "'thermometer' contains 'her'"
    assert "the" not in result, "'the' does not contain 'her'"

    print(f"  PASS: test_find_containing (found {len(result)} words)")


def test_containment_graph():
    """Phase 1 - Test 4: Build containment graph."""
    # Use words where substring appears at the START, avoiding the off-by-one
    words = ["attention", "at", "tent"]
    graph = build_containment_graph(words)

    # "attention" contains "at" at position 0 -> range(9-2)=range(7) covers 0 ✓
    # "attention" contains "tent" at position 2 -> range(9-4)=range(5) covers 2 ✓
    assert "at" in graph["attention"], "'attention' should contain 'at'"
    assert "tent" in graph["attention"], "'attention' should contain 'tent'"

    # "at" should not contain "attention" or "tent"
    assert "attention" not in graph["at"], "'at' cannot contain 'attention'"
    assert "tent" not in graph["at"], "'at' cannot contain 'tent'"

    print(f"  PASS: test_containment_graph")


# ---- Phase 2 Tests ----

def test_all_pairs_small():
    """Phase 2 - Test 1: Find all substring pairs in small list."""
    words = ["cat", "concatenate", "ate", "at"]
    pairs = find_all_substring_pairs(words)

    pair_set = set(pairs)
    # "concatenate" contains: "cat", "ate", "at"
    assert ("concatenate", "cat") in pair_set, "concatenate contains cat"
    assert ("concatenate", "ate") in pair_set, "concatenate contains ate"
    assert ("concatenate", "at") in pair_set, "concatenate contains at"
    # "cat" contains "at"
    assert ("cat", "at") in pair_set, "cat contains at"
    # "ate" contains "at"
    assert ("ate", "at") in pair_set, "ate contains at"

    # No self-pairs
    for a, b in pairs:
        assert a != b, f"Self-pair found: ({a}, {b})"

    print(f"  PASS: test_all_pairs_small ({len(pairs)} pairs)")


def test_all_pairs_no_match():
    """Phase 2 - Test 2: Words with no substring relationships."""
    words = ["abc", "def", "ghi"]
    pairs = find_all_substring_pairs(words)
    assert len(pairs) == 0, f"Expected 0 pairs, got {len(pairs)}"
    print("  PASS: test_all_pairs_no_match")


def test_longest_chain_basic():
    """Phase 2 - Test 3: Find longest substring chain."""
    words = ["cat", "concatenate", "ate", "at", "a"]
    chain, length = longest_chain(words)

    # "concatenate" -> "cat" -> "at" -> "a" (length 4)
    assert length >= 4, f"Longest chain should be >= 4, got {length}"

    # Verify chain validity
    for i in range(len(chain) - 1):
        assert is_substring(chain[i + 1], chain[i]), \
            f"'{chain[i]}' should contain '{chain[i+1]}'"

    assert len(chain) == len(set(chain)), "Chain should have distinct words"

    print(f"  PASS: test_longest_chain_basic (length {length}: {' -> '.join(chain)})")


def test_longest_chain_from_file():
    """Phase 2 - Test 4: Chain from small data file."""
    words = load_words('data/words_small.txt')
    chain, length = longest_chain(words)

    assert length >= 3, f"Should find chain of length >= 3, got {length}"

    for i in range(len(chain) - 1):
        assert is_substring(chain[i + 1], chain[i]), \
            f"'{chain[i]}' should contain '{chain[i+1]}'"

    print(f"  PASS: test_longest_chain_from_file (length {length})")


# ---- Phase 3 Tests ----

def test_trie_matches_brute():
    """Phase 3 - Test 1: Trie-based results should match brute-force."""
    words = load_words('data/words_small.txt')

    try:
        brute_pairs = set(find_all_substring_pairs(words))
    except NotImplementedError:
        brute_pairs = None

    trie_pairs = set(find_pairs_with_trie(words))

    if brute_pairs is not None:
        missing = brute_pairs - trie_pairs
        extra = trie_pairs - brute_pairs
        assert missing == set(), f"Trie missing pairs: {missing}"
        assert extra == set(), f"Trie has extra pairs: {extra}"

    assert len(trie_pairs) > 0, "Should find some pairs"
    print(f"  PASS: test_trie_matches_brute ({len(trie_pairs)} pairs)")


def test_trie_medium():
    """Phase 3 - Test 2: Medium word list."""
    words = load_words('data/words_medium.txt')
    pairs = find_pairs_with_trie(words)

    assert len(pairs) > 0, "Should find substring pairs"
    pair_set = set(pairs)

    # "string" contains "ring", "in"
    if "string" in words and "ring" in words:
        assert ("string", "ring") in pair_set, "string contains ring"

    print(f"  PASS: test_trie_medium ({len(pairs)} pairs from {len(words)} words)")


def test_trie_large():
    """Phase 3 - Test 3: Large word list within 5 seconds."""
    words = load_words('data/words_large.txt')

    class TimeoutError(Exception):
        pass

    def handler(signum, frame):
        raise TimeoutError()

    old_handler = signal.signal(signal.SIGALRM, handler)
    signal.alarm(5)

    try:
        pairs = find_pairs_with_trie(words)
        signal.alarm(0)
    except TimeoutError:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)
        raise AssertionError("TIMEOUT: Solution took longer than 5 seconds")
    finally:
        signal.signal(signal.SIGALRM, old_handler)

    assert len(pairs) > 50, \
        f"Should find many pairs in {len(words)} words, got {len(pairs)}"

    for a, b in pairs:
        assert a != b, f"Self-pair: ({a}, {b})"

    print(f"  PASS: test_trie_large ({len(pairs)} pairs from {len(words)} words)")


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

    phase1_tests = [test_is_substring, test_suffix_trie,
                    test_find_containing, test_containment_graph]
    phase2_tests = [test_all_pairs_small, test_all_pairs_no_match,
                    test_longest_chain_basic, test_longest_chain_from_file]
    phase3_tests = [test_trie_matches_brute, test_trie_medium]

    total_passed = 0
    total_failed = 0

    if phase_filter is None or phase_filter == "Phase1":
        p, f = run_phase("Phase 1: Bug Fixing", phase1_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase2":
        p, f = run_phase("Phase 2: Substring Pairs & Chains", phase2_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase3":
        p, f = run_phase("Phase 3: Trie Optimization", phase3_tests)
        total_passed += p
        total_failed += f

    print(f"\n{'='*50}")
    print(f"  TOTAL: {total_passed} passed, {total_failed} failed")
    print(f"{'='*50}")


if __name__ == '__main__':
    main()
