"""Test suite for Maximize Unique Characters."""

import sys
import signal
from utils import (
    load_words, unique_chars, unique_chars_in_selection,
    total_length, word_efficiency, remove_dominated_words
)
from solve import greedy_select, preprocess_words, maximize_unique_chars, maximize_unique_chars_optimized


def test_unique_chars():
    """Phase 1 - Test 1: Verify unique character counting."""
    assert unique_chars("hello") == {'h', 'e', 'l', 'o'}, \
        "hello should have 4 unique chars"
    assert unique_chars("aaa") == {'a'}, \
        "aaa should have 1 unique char"
    combined = unique_chars_in_selection(["abc", "cde"])
    assert combined == {'a', 'b', 'c', 'd', 'e'}, \
        f"Expected {{a,b,c,d,e}}, got {combined}"
    print("  PASS: test_unique_chars")


def test_word_efficiency():
    """Phase 1 - Test 2: Verify word efficiency calculation."""
    # "abc" has 3 unique chars in 3 chars = efficiency 1.0
    eff_abc = word_efficiency("abc")
    assert abs(eff_abc - 1.0) < 0.01, \
        f"'abc' efficiency should be 1.0, got {eff_abc}"

    # "aaa" has 1 unique char in 3 chars = efficiency 0.333
    eff_aaa = word_efficiency("aaa")
    assert eff_aaa < 0.5, \
        f"'aaa' efficiency should be ~0.33, got {eff_aaa}"

    # "abc" should be more efficient than "aaa"
    assert eff_abc > eff_aaa, \
        f"'abc' ({eff_abc}) should be more efficient than 'aaa' ({eff_aaa})"

    print("  PASS: test_word_efficiency")


def test_remove_dominated():
    """Phase 1 - Test 3: Verify dominated word removal."""
    # "ab" is dominated by "abc" (superset of chars, "abc" is longer but...
    # actually "ab" chars ⊂ "abc" chars, and "abc" is longer, so "ab" IS dominated
    # because "abc" covers more chars)
    # Wait — the function removes w1 if there exists w2 with s1 ⊂ s2 and len(w2) <= len(w1)
    # "ab" (len 2) vs "abc" (len 3): s1={a,b} ⊂ s2={a,b,c}, len(w2)=3 > len(w1)=2
    # So "ab" is NOT dominated (abc is longer)
    # "ab" vs "ac" (len 2): s1={a,b} ⊄ s2={a,c}
    # Let's use: ["hi", "hiya", "hey"] 
    # "hi" chars={h,i}, "hiya" chars={h,i,y,a} ⊃ {h,i}, len("hiya")=4 > len("hi")=2 → not dominated
    # For the bug to show: the function currently checks len(w2) >= len(w1) instead of <=
    # So with the bug, "hi" IS removed (wrongly) because "hiya" has superset AND len >= 
    
    words = ["hi", "hiya", "xyz","boat", "boot"]
    # words = ["hi", "hiya", "boat", "boot"]
    result = remove_dominated_words(words)
    
    # "hi" chars ⊂ "hiya" chars, but "hiya" is LONGER, so "hi" is NOT dominated
    # (keeping "hi" saves budget while "hiya" costs more)
    assert "hi" in result, \
        f"'hi' should NOT be removed (hiya is longer). Got: {result}"
    assert "xyz" in result, \
        f"'xyz' should be kept (not dominated). Got: {result}"
    assert "boat" in result, \
        f"'boat' should be kept (not dominated). Got: {result}"
    assert "boot" not in result, \
        f"'boot' should be removed (dominated by 'boat'). Got: {result}"
    
    print(f"  PASS: test_remove_dominated (kept {len(result)} of 5 words: {result})")


def test_greedy_basic():
    """Phase 1 - Test 4: Verify greedy selection produces valid results."""
    # check that greedy selection uses remove_dominated and respects budget
    words = ["abc", "boat", "boot", "xyz", "too", "top","abcdefg","abcdef"]
    budget = 6

    selected, unique_count = greedy_select(words, budget)
    # print(f"  Greedy selected: {selected} with {unique_count} unique chars")
    # Total length should be within budget
    # print(f"  Selected: {selected}, unique chars: {unique_count}")
    assert total_length(selected) <= budget, \
        f"Total length {total_length(selected)} exceeds budget {budget}"

    # Should select some words
    assert len(selected) > 0, "Should select at least one word"

    # Unique count should match the actual unique chars
    actual_unique = len(unique_chars_in_selection(selected))
    assert unique_count == actual_unique, \
        f"Reported {unique_count} unique chars, actual is {actual_unique}"

    print(f"  PASS: test_greedy_basic (selected {len(selected)} words, "
          f"{unique_count} unique chars)")


# ---- Phase 2 Tests ----

def test_maximize_small():
    """Phase 2 - Test 1: Small word list, known optimal."""
    words = ["abc", "def", "ghi"]
    budget = 6

    selected, count = maximize_unique_chars(words, budget)

    assert total_length(selected) <= budget, \
        f"Over budget: {total_length(selected)} > {budget}"
    # Optimal: pick any 2 words → 6 unique chars
    assert count == 6, \
        f"Should get 6 unique chars from 2 three-letter words, got {count}"

    print(f"  PASS: test_maximize_small ({count} unique chars)")


def test_maximize_overlap():
    """Phase 2 - Test 2: Words with overlapping characters."""
    words = ["abc", "bcd", "cde", "xyz"]
    budget = 6

    selected, count = maximize_unique_chars(words, budget)

    # print(f"  Selected: {selected}, unique chars: {count}")
    assert total_length(selected) <= budget
    # Best: "abc" + "xyz" = 6 unique chars, length 6
    # or "cde" + "xyz" = 6 unique, length 6
    # But "abc" + "cde" = {a,b,c,d,e} = 5, worse
    assert count >= 6, \
        f"Optimal is 6 unique chars, got {count}"

    print(f"  PASS: test_maximize_overlap ({count} unique, selected: {selected})")


def test_maximize_budget_constraint():
    """Phase 2 - Test 3: Budget forces suboptimal character coverage."""
    words = ["abcdefghij", "klm", "nop"]
    budget = 6

    selected, count = maximize_unique_chars(words, budget)

    assert total_length(selected) <= budget
    # "abcdefghij" is length 10, over budget
    # Best within budget: "klm" + "nop" = 6 unique chars, length 6
    assert count == 6, f"Expected 6, got {count}"
    assert "abcdefghij" not in selected, "10-letter word shouldn't fit in budget 6"

    print(f"  PASS: test_maximize_budget_constraint ({count} unique)")


def test_maximize_from_file():
    """Phase 2 - Test 4: Solve from the small data file."""
    words = load_words('data/words_medium.txt')
    budget = 15

    selected, count = maximize_unique_chars(words, budget)

    assert total_length(selected) <= budget
    assert count > 0
    # Verify correctness
    actual = len(unique_chars_in_selection(selected))
    assert count == actual, f"Reported {count}, actual {actual}"

    print(f"  PASS: test_maximize_from_file ({count} unique from "
          f"{len(selected)} words, budget {budget}) selected: {selected}")


# ---- Phase 3 Tests ----

def test_optimized_matches_brute():
    """Phase 3 - Test 1: Optimized should match brute-force on small input."""
    words = ["abc", "def", "ghi", "jkl", "xyz"]
    budget = 9

    try:
        _, brute_count = maximize_unique_chars(words, budget)
    except NotImplementedError:
        brute_count = None

    _, opt_count = maximize_unique_chars_optimized(words, budget)

    if brute_count is not None:
        assert opt_count == brute_count, \
            f"Optimized ({opt_count}) != brute force ({brute_count})"

    assert opt_count >= 9, f"Should get at least 9 unique chars, got {opt_count}"
    print(f"  PASS: test_optimized_matches_brute ({opt_count} unique)")


def test_optimized_large():
    """Phase 3 - Test 2: Must handle 500+ words within 5 seconds."""
    words = load_words('data/words_large.txt')
    budget = 5

    # Set 5-second timeout
    class TimeoutError(Exception):
        pass

    def handler(signum, frame):
        raise TimeoutError("Exceeded 5-second time limit")

    old_handler = signal.signal(signal.SIGALRM, handler)
    signal.alarm(5)

    try:
        selected, count = maximize_unique_chars_optimized(words, budget)
        signal.alarm(0)
    except TimeoutError:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)
        raise AssertionError("TIMEOUT: Solution took longer than 5 seconds")
    finally:
        signal.signal(signal.SIGALRM, old_handler)

    assert total_length(selected) <= budget
    actual = len(unique_chars_in_selection(selected))
    assert count == actual

    # With 500 random words and budget 30, should cover most of the alphabet
    assert count >= 20, \
        f"With 500 words and budget 30, should cover 20+ chars, got {count}"

    print(f"  PASS: test_optimized_large ({count} unique from "
          f"{len(selected)} words out of {len(words)}, budget {budget})")


def test_optimized_medium():
    """Phase 3 - Test 3: Medium word list with known good coverage."""
    words = load_words('data/words_medium.txt')
    budget = 20

    _, count = maximize_unique_chars_optimized(words, budget)
    assert count >= 15, \
        f"Should cover 15+ unique chars with budget 20, got {count}"

    print(f"  PASS: test_optimized_medium ({count} unique, budget 20)")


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

    phase1_tests = [test_unique_chars, test_word_efficiency,
                    test_remove_dominated, test_greedy_basic]
    phase2_tests = [test_maximize_small, test_maximize_overlap,
                    test_maximize_budget_constraint, test_maximize_from_file]
    phase3_tests = [test_optimized_matches_brute,
                    test_optimized_medium]

    total_passed = 0
    total_failed = 0

    if phase_filter is None or phase_filter == "Phase1":
        p, f = run_phase("Phase 1: Bug Fixing", phase1_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase2":
        p, f = run_phase("Phase 2: Core Solver", phase2_tests)
        total_passed += p
        total_failed += f

    if phase_filter is None or phase_filter == "Phase3":
        p, f = run_phase("Phase 3: Optimization", phase3_tests)
        total_passed += p
        total_failed += f

    print(f"\n{'='*50}")
    print(f"  TOTAL: {total_passed} passed, {total_failed} failed")
    print(f"{'='*50}")


if __name__ == '__main__':
    main()
