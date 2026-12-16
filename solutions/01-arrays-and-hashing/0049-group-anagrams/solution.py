# LeetCode 49. Group Anagrams (Medium)
# Track: B.Tech 3rd Sem DSA | Topic: Arrays & Hashing (7/10)
# URL: https://leetcode.com/problems/group-anagrams/
# Date: 2026-12-16

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
        base = ord("a")

        for s in strs:
            counts = [0] * 26
            for ch in s:
                counts[ord(ch) - base] += 1
            groups[tuple(counts)].append(s)

        return list(groups.values())
