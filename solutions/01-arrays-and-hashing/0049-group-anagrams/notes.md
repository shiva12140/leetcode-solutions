# 49. Group Anagrams

- **Difficulty:** Medium
- **Topic Track:** Arrays & Hashing (7/10)
- **Topics:** Array, Hash Table, String, Sorting
- **Link:** https://leetcode.com/problems/group-anagrams/
- **Solved:** 2026-12-16

# LeetCode #49: Group Anagrams (Medium)

### Approach
Two strings are anagrams if and only if they have the exact same frequency for every character. For each string, we build a 26-element frequency array for `'a'`–`'z'` and convert it to a hashable `tuple` to use as a dictionary key in `groups`. Appending each string to `groups[tuple(counts)]` partitions all anagrams together in a single pass without sorting individual strings.

### Time Complexity
- **$O(N \cdot K)$**, where $N$ is the number of strings in `strs` and $K$ is the maximum string length (equivalently $O(N + \sum |s|)$).
- Counting characters takes $O(|s|)$ per string, while initializing the 26-slot array and converting it to a tuple take constant $O(26) = O(1)$ time per string.

### Space Complexity
- **$O(N \cdot K)$** to store all input strings inside `groups` and return them in `list(groups.values())`.
- Each key is a fixed-size 26-integer tuple ($O(1)$ per distinct group, at most $O(N)$ across all keys).

### Edge Cases
- **Empty strings (`[""]` or `["", ""]`)**: The inner character loop does not run, so empty strings map cleanly to the all-zero 26-tuple and group together.
- **Empty list (`[]`) or all unique strings**: `defaultdict` never receives entries for `[]` (returning `[]`), and non-anagrams each land in their own single-element list.
- **Alphabet assumption**: Indexing with `ord(ch) - ord("a")` into a length-26 list assumes lowercase ASCII `'a'`–`'z'` only; uppercase or Unicode inputs would raise `IndexError`.
