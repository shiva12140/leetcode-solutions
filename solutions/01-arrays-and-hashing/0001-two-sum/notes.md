# 1. Two Sum

- **Difficulty:** Easy
- **Topic Track:** Arrays & Hashing (1/10)
- **Topics:** Array, Hash Table
- **Link:** https://leetcode.com/problems/two-sum/
- **Solved:** 2026-12-10

# LeetCode #1: Two Sum (Easy)

### Approach
Perform a single pass over `nums` while maintaining a hash map (`seen`) that maps each visited value to its index. For each element `num` at index `i`, compute `complement = target - num` and check whether `complement` already exists in `seen`. Checking `seen` *before* inserting `seen[num] = i` prevents an element from pairing with itself while ensuring any valid earlier partner is found and returned immediately as `[seen[complement], i]`.

### Time Complexity
- **$O(n)$**, where $n$ is `len(nums)`: the array is traversed once, and each dictionary lookup and insertion runs in $O(1)$ average time.

### Space Complexity
- **$O(n)$**: in the worst case, `seen` stores up to $n - 1$ (or $n$ if no match exists) value-to-index entries.

### Edge Cases
- **Duplicate values (e.g., `nums = [3, 3], target = 6`):** Checking `complement in seen` prior to `seen[num] = i` avoids matching index `0` with itself on the first iteration, then correctly pairs index `0` and index `1` on the second.
- **Negative numbers and zeros (e.g., `nums = [-3, 0, 3], target = 0`):** Computing `target - num` in a hash map handles negative integers, zeros, and non-monotonic inputs identically without sorting or sign checks.
- **No valid pair / empty input:** If no two elements sum to `target` (or `len(nums) < 2`), the loop completes and returns `[]`.
