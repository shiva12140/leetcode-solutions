# LeetCode 1. Two Sum (Easy)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (1/10)
# URL: https://leetcode.com/problems/two-sum/
# Date: 2026-12-10

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []
