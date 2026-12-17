# LeetCode 347. Top K Frequent Elements (Medium)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (8/10)
# URL: https://leetcode.com/problems/top-k-frequent-elements/
# Date: 2026-12-18

from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)

        result: list[int] = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result
        return result

