# LeetCode 560. Subarray Sum Equals K (Medium)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (10/10)
# URL: https://leetcode.com/problems/subarray-sum-equals-k/
# Date: 2026-12-19

from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        prefix_sum = 0
        prefix_counts = {0: 1}

        for num in nums:
            prefix_sum += num
            count += prefix_counts.get(prefix_sum - k, 0)
            prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1

        return count
