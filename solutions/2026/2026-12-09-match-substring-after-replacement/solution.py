# LeetCode 2301. Match Substring After Replacement (Hard)
# URL: https://leetcode.com/problems/match-substring-after-replacement/
# Date: 2026-12-09

from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        pos_mask: dict[str, int] = {}
        for i, ch in enumerate(s):
            pos_mask[ch] = pos_mask.get(ch, 0) | (1 << i)

        allowed: dict[str, set[str]] = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        valid_mask: dict[str, int] = {}
        for ch in set(sub):
            mask = pos_mask.get(ch, 0)
            for new_ch in allowed[ch]:
                mask |= pos_mask.get(new_ch, 0)
            valid_mask[ch] = mask

        it = iter(sub)
        ans = valid_mask[next(it)]
        for ch in it:
            ans = (ans << 1) & valid_mask[ch]
            if not ans:
                return False
        return bool(ans)
