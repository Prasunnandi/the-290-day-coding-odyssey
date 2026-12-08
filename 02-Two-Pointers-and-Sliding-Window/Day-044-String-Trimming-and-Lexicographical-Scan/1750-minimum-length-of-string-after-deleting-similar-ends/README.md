# 1750. Minimum Length of String After Deleting Similar Ends

## Problem Description
Given a string `s` consisting only of characters `'a'`, `'b'`, and `'c'`. You are asked to apply the following algorithm on the string any number of times:
1. Pick a **non-empty** prefix from the string `s` where all the characters in the prefix are equal.
2. Pick a **non-empty** suffix from the string `s` where all the characters in the suffix are equal.
3. The prefix and the suffix should not intersect at any index.
4. The characters from the prefix and suffix must be the same.
5. Delete both the prefix and the suffix.

Return *the **minimum length** of* `s` *after performing the above operation any number of times (possibly zero times)*.

[LeetCode Problem Link](https://leetcode.com/problems/minimum-length-of-string-after-deleting-similar-ends/)

---

## 1. Algorithmic Principle: Symmetric Edge Stripping

- Loop strictly while `left < right` (so prefix and suffix contain distinct indices!) and `s[left] == s[right]`.
- Consume all consecutive copies of `ch = s[left]` from both `left` inward and `right` inward.
- Remaining length is always `right - left + 1` (yields `0` cleanly when pointers cross).

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ each index inspected at most once.
- **Space Complexity:** $O(1)$ constant auxiliary registers.
