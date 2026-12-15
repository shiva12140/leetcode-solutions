# 238. Product of Array Except Self

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (6/10)
- **Topics:** Array, Prefix Sum
- **Link:** https://leetcode.com/problems/product-of-array-except-self/
- **Solved:** 2026-12-15

# LeetCode #238: Product of Array Except Self (Medium)

### Approach
For any index `i`, the product of all elements except `nums[i]` equals the product of elements to its left (`prefix`) multiplied by the product of elements to its right (`suffix`). The first forward pass stores the running `prefix` product of `nums[0..i-1]` directly in `answer[i]` before multiplying `nums[i]` into `prefix`. The second backward pass maintains the running `suffix` product of `nums[i+1..n-1]` and multiplies it into `answer[i]`, producing the full product without using division.

### Time Complexity
- **`O(n)`** — The array of length `n` is traversed twice sequentially (`for i in range(n)` and `for i in range(n - 1, -1, -1)`), doing `O(1)` work per element.

### Space Complexity
- **`O(1)` auxiliary space** (excluding the output array `answer`) — Only scalar variables (`n`, `prefix`, `suffix`, and `i`) are allocated beyond the returned list (`O(n)` total space if `answer` is counted).

### Edge Cases
- **Single zero (e.g., `[1, 2, 0, 4]`):** Because division is avoided, the zero index receives the product of all non-zero elements (`8`), while every other index includes the `0` in its prefix or suffix product and evaluates to `0`.
- **Two or more zeros (e.g., `[0, 2, 0, 4]`):** Every index has at least one `0` in either its prefix or suffix, so the entire result is `[0, 0, 0, 0]`.
- **Minimum length & negatives (e.g., `[-1, 1]`):** An array of length 2 cleanly yields `[b, a]` (`[1, -1]`), and negative values preserve sign parity through standard multiplication without special-casing.
