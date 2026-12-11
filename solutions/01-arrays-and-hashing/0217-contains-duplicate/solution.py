# LeetCode 217. Contains Duplicate (Easy)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (2/10)
# URL: https://leetcode.com/problems/contains-duplicate/
# Date: 2026-12-11

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen: set[int] = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
