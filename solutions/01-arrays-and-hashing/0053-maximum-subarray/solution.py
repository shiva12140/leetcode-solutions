# LeetCode 53. Maximum Subarray (Medium)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (5/10)
# URL: https://leetcode.com/problems/maximum-subarray/
# Date: 2026-12-14

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = 0
        max_sum = nums[0]

        for num in nums:
            if current_sum < 0:
                current_sum = num
            else:
                current_sum += num
            if current_sum > max_sum:
                max_sum = current_sum

        return max_sum
