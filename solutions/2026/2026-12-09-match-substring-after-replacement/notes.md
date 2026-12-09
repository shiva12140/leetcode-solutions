# 2301. Match Substring After Replacement

- **Difficulty:** Hard
- **Topics:** Array, Hash Table, String, String Matching
- **Link:** https://leetcode.com/problems/match-substring-after-replacement/
- **Solved:** 2026-12-09

# LeetCode #2301 — Match Substring After Replacement (Hard)

## Approach
Build an $N$-bit mask `pos_mask[ch]` for each character in `s`, then OR `pos_mask[ch]` with `pos_mask[new_ch]` for every `new_ch` in `allowed[ch]` so bit `i` of `valid_mask[ch]` is `1` iff `s[i]` can match `ch` directly or via one replacement. This reduces matching to Shift-And bit-parallelism, where `ans` tracks all indices `i` in `s` at which the processed prefix of `sub` can end. For each subsequent character `ch` in `sub`, `(ans << 1) & valid_mask[ch]` advances valid match end positions from `i - 1` to `i` and filters to indices where `s[i]` can match `ch`. Returning `False` immediately whenever `ans` becomes `0` short-circuits impossible prefixes, and any nonzero `ans` at the end confirms a valid substring match.

## Time Complexity
**$O\!\left((N + M + K) \cdot \frac{N}{w}\right)$**, where $N = |s|$, $M = |sub|$, $K = |mappings|$, and $w$ is the bigint word size (in bits):
- Constructing `pos_mask` performs $N$ bit-shifts and ORs on up to $N$-bit Python integers: $O(N \cdot N / w)$.
- Building `allowed` takes $O(K)$, and building `valid_mask` ORs at most $K + \min(M, |\Sigma|)$ masks of size $N$: $O((M + K) \cdot N / w)$.
- The Shift-And loop runs at most $M - 1$ bitwise shift/AND operations on $N$-bit masks: $O(M \cdot N / w)$.

## Space Complexity
**$O\!\left(\min(N, |\Sigma|) \cdot \frac{N}{w} + K\right)$** words (where $|\Sigma|$ is the number of distinct characters in `s` and `sub`):
- `pos_mask` and `valid_mask` each store at most $\min(N, |\Sigma|)$ and $\min(M, |\Sigma|)$ $N$-bit integers, respectively, and `ans` holds one $N$-bit integer.
- `allowed` stores at most $K$ unique replacement pairs across its sets.

## Edge Cases
- **Single-character `sub` (`len(sub) == 1`)**: `next(it)` consumes the sole character, the `for ch in it` loop does not run, and `bool(ans)` returns whether `sub[0]` (or any mapped replacement) appears anywhere in `s`. Note that an empty `sub` would raise `StopIteration`, which LeetCode constraints (`1 <= sub.length <= s.length`) preclude.
- **Unmatched characters or `len(sub) > len(s)`**: Missing characters in `s` default to `0` in `pos_mask.get(..., 0)`, immediately zeroing `ans` and returning `False`; similarly, shifting beyond index `N - 1` zeroes `ans` because all `valid_mask` bits above `N - 1` are `0`.
- **Single-hop replacements & duplicate mappings**: `allowed` deduplicates repeated `[old, new]` pairs using a `set`, and `valid_mask` only applies one level of `allowed[ch]` (avoiding invalid transitive chains like `a -> b -> c`).
