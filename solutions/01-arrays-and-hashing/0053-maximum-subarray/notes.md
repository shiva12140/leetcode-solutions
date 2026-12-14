# 53. Maximum Subarray

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (5/10)
- **Topics:** Array, Divide and Conquer, Dynamic Programming
- **Link:** https://leetcode.com/problems/maximum-subarray/
- **Solved:** 2026-12-14

### LeetCode #53: Maximum Subarray (Medium)

- **Approach**: This solution uses Kadane's algorithm to maintain `current_sum`, the maximum subarray sum ending at the current element, alongside the global `max_sum`. If `current_sum` becomes negative before the current element, keeping it as a prefix would only reduce the total, so `current_sum` is reset to `num` to start a fresh subarray. Otherwise, extending the existing subarray with `num` cannot hurt, so `current_sum` is incremented and `max_sum` is updated whenever a new maximum is found.
- **Time Complexity**: $O(n)$, where $n$ is `len(nums)`, because the array is traversed in a single pass with $O(1)$ work per element.
- **Space Complexity**: $O(1)$, since only two scalar variables (`current_sum` and `max_sum`) are maintained regardless of input size.
- **Edge Cases**:
  - **All-negative arrays** (e.g., `[-3, -1, -4]`): Initializing `max_sum = nums[0]` and resetting `current_sum = num` (rather than `0`) ensures the algorithm returns the largest single negative element (`-1`) instead of `0`.
  - **Single-element arrays** (e.g., `[-5]` or `[7]`): Works cleanly since `max_sum` starts at `nums[0]` and `current_sum` becomes `nums[0]` on the sole iteration.
  - **Leading zeros or zero-sum prefixes**: When `current_sum == 0`, the `else` branch adds `num` (`0 + num == num`), behaving identically to starting a new subarray at `num`.
