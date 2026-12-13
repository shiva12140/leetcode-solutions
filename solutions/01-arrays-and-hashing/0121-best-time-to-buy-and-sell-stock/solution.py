# LeetCode 121. Best Time to Buy and Sell Stock (Easy)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (4/10)
# URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Date: 2026-12-13

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices:
            return 0

        min_price = prices[0]
        max_profit = 0

        for price in prices[1:]:
            if price < min_price:
                min_price = price
            elif price - min_price > max_profit:
                max_profit = price - min_price

        return max_profit
