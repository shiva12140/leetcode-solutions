# 128. Longest Consecutive Sequence

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (9/10)
- **Topics:** Array, Hash Table, Union-Find
- **Link:** https://leetcode.com/problems/longest-consecutive-sequence/
- **Solved:** 2026-12-18

- **Approach**: Store all numbers in a `set` for `O(1)` average lookups. Only start counting a consecutive run when `num - 1` is absent from the set, ensuring each consecutive sequence is scanned forward exactly once.
- **Time Complexity**: `O(n)` average, because building the set takes linear time and each distinct value is visited at most once as a sequence start and at most once inside the inner `while` loop.
- **Space Complexity**: `O(n)` for the `num_set` hash set.
- **Edge Cases**:
  - Empty input `[]` returns `0`.
  - Duplicate values (e.g., `[1, 0, 1, 2]`) are deduplicated cleanly by the set without inflating sequence length.
  - Negative numbers and single-element arrays are handled uniformly.
