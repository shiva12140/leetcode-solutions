# 560. Subarray Sum Equals K

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (10/10)
- **Topics:** Array, Hash Table, Prefix Sum
- **Link:** https://leetcode.com/problems/subarray-sum-equals-k/
- **Solved:** 2026-12-19

# LeetCode #560: Subarray Sum Equals K (Medium)

### Approach
Maintain a running `prefix_sum` while iterating through `nums`, alongside a hash map `prefix_counts` recording how many times each prefix sum has been seen so far. Because any contiguous subarray sum equals `prefix_sum - prev_prefix_sum`, counting subarrays summing to `k` that end at the current index reduces to looking up `prefix_counts.get(prefix_sum - k, 0)`. Initializing `prefix_counts` with `{0: 1}` accounts for subarrays starting at index `0` whose total directly equals `k`. Querying `prefix_counts` *before* incrementing `prefix_counts[prefix_sum]` ensures only strictly earlier prefixes are matched.

### Time Complexity
**$O(n)$** — Single pass over `nums` of length $n$, with $O(1)$ average-case hash map lookups and updates per element.

### Space Complexity
**$O(n)$** — In the worst case (all prefix sums distinct), `prefix_counts` stores up to $n + 1$ entries.

### Edge Cases
- **Negative numbers in `nums`**: Unlike a two-pointer sliding window (which relies on monotonicity), prefix sums with a hash map handle negative values and zeros accurately.
- **`k == 0`**: Checking `prefix_sum - k` before inserting the current `prefix_sum` prevents a prefix from matching itself and falsely counting an empty subarray.
- **Subarray starting at index `0` (e.g., `nums = [k]`)**: Seeding `prefix_counts = {0: 1}` ensures `prefix_sum - k == 0` resolves to a count of `1` on the first match.
