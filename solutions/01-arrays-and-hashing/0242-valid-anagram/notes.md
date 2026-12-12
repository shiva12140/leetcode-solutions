# 242. Valid Anagram

- **Difficulty:** Easy
- **Topic Track:** Arrays & Hashing (3/10)
- **Topics:** Hash Table, String, Sorting
- **Link:** https://leetcode.com/problems/valid-anagram/
- **Solved:** 2026-12-12

# LeetCode #242 — Valid Anagram (Easy)

## Approach

Two strings are anagrams if and only if they contain the exact same characters with identical frequencies. The solution first checks `len(s) != len(t)` to reject mismatched lengths in $O(1)$ time, then builds character-frequency hash maps for both strings using `collections.Counter`. Because dictionary equality in Python compares both the key set and each key's mapped count, `Counter(s) == Counter(t)` directly verifies whether `t` is a permutation of `s`.

## Time Complexity

- **$O(n)$**, where $n = \text{len}(s) = \text{len}(t)$ (after the $O(1)$ length guard). Constructing each `Counter` iterates through its string once in $O(n)$ time, and comparing the two maps takes $O(k)$ time for $k \le n$ distinct characters.

## Space Complexity

- **$O(k)$** (or **$O(1)$** for a fixed alphabet such as 26 lowercase English letters, and **$O(n)$** in the general Unicode case), where $k$ is the number of distinct characters stored across the two `Counter` hash maps.

## Edge Cases

- **Unequal lengths** (`s = "ab"`, `t = "a"`): Returned `False` immediately by the length check before allocating any `Counter`.
- **Empty or single-character strings** (`s = ""`, `t = ""`): Equal empty `Counter` maps compare as `True` without special-casing.
- **Same character set, different frequencies** (`s = "aabb"`, `t = "abbb"`): Same length and distinct keys, but `Counter` equality catches the mismatched counts and returns `False`.
