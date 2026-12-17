# 347. Top K Frequent Elements

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (8/10)
- **Topics:** Array, Hash Table, Divide and Conquer, Sorting, Heap (Priority Queue), Bucket Sort, Counting, Quickselect
- **Link:** https://leetcode.com/problems/top-k-frequent-elements/
- **Solved:** 2026-12-18

- **Approach**: Count element frequencies with `Counter`, then group numbers into frequency buckets indexed from `1` to `len(nums)`. Iterating buckets from highest frequency downward yields the top `k` frequent elements without sorting the unique frequencies.
- **Time Complexity**: `O(n)` where `n = len(nums)`, because counting, bucketing, and scanning the buckets each take linear time.
- **Space Complexity**: `O(n)` for the frequency map and bucket array.
- **Edge Cases**:
  - Single-element array (`nums = [1], k = 1`) returns immediately on the first non-empty bucket.
  - All elements identical (`freq = len(nums)`) fits cleanly because `buckets` has length `len(nums) + 1`.
  - Negative values work transparently as dictionary keys and bucket entries.
