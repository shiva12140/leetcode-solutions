# LeetCode 238. Product of Array Except Self (Medium)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (6/10)
# URL: https://leetcode.com/problems/product-of-array-except-self/
# Date: 2026-12-15

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        prefix = 1
        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= suffix
            suffix *= nums[i]

        return answer
