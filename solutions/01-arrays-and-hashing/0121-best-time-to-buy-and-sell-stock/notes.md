# 121. Best Time to Buy and Sell Stock

- **Difficulty:** Easy
- **Topic Track:** Arrays & Hashing (4/10)
- **Topics:** Array, Dynamic Programming
- **Link:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
- **Solved:** 2026-12-13

# LeetCode #121: Best Time to Buy and Sell Stock (Easy)

## Approach
Use a single greedy pass while tracking the lowest price seen so far (`min_price`) and the best profit achievable up to the current day (`max_profit`). At each day, either update `min_price` if the current price is lower, or compute `price - min_price` and update `max_profit` if it improves the best profit. Because `min_price` is always updated from earlier days before selling on a later day, this guarantees the buy happens strictly before the sell without checking all `O(n²)` pairs.

## Time Complexity
- **`O(n)`**, where `n = len(prices)`: each element is visited once in the single `for` loop with `O(1)` work per iteration.

## Space Complexity
- **`O(n)` as written** (or **`O(1)`** conceptually): `min_price` and `max_profit` use constant space, but `prices[1:]` allocates a slice copy of length `n - 1` in Python (replacing it with `for price in prices:` or index iteration eliminates the copy for true `O(1)` auxiliary space).

## Edge Cases
- **Empty array (`[]`)**: Guarded by `if not prices: return 0`, preventing an `IndexError` on `prices[0]`.
- **Single-day prices (`[5]`)**: `prices[1:]` is empty, the loop does not execute, and `0` is returned.
- **Strictly decreasing prices (`[7, 6, 4, 3, 1]`)**: Every element updates `min_price`, `max_profit` is never increased, and `0` (no transaction) is returned.
