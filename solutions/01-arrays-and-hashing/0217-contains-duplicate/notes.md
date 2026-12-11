# 217. Contains Duplicate

- **Difficulty:** Easy
- **Topic Track:** Arrays & Hashing (2/10)
- **Topics:** Array, Hash Table, Sorting
- **Link:** https://leetcode.com/problems/contains-duplicate/
- **Solved:** 2026-12-11

# LeetCode #217: Contains Duplicate (Easy)

## Approach
Maintain a hash set `seen` to track previously visited elements while scanning `nums` in a single pass. For each element `num`, check if it is already present in `seen`; if so, return `True` immediately. Otherwise, add `num` to `seen` and continue. Because hash set lookups and insertions run in $O(1)$ average time, this avoids $O(n^2)$ pairwise comparisons and the $O(n \log n)$ cost of sorting.

## Time Complexity
- **$O(n)$ average** (where $n$ is the length of `nums`): Each element performs at most one hash set lookup and one insertion in $O(1)$ average time, with early termination on the first duplicate encountered.

## Space Complexity
- **$O(n)$**: In the worst case where all elements are distinct, `seen` stores all $n$ integers.

## Edge Cases
- **Empty or single-element input (`[]`, `[42]`)**: Cannot contain duplicates; the loop completes without hitting `num in seen` and returns `False`.
- **All unique elements**: Exercises the worst-case $O(n)$ time and space path before returning `False`.
- **Negative numbers and zeros (e.g., `[0, -1, 0]`)**: Handled identically to positive integers via Python's built-in `int` hashing and equality.
