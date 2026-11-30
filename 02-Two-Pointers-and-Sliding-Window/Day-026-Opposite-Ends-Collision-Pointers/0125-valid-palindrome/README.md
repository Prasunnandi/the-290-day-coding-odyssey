# 0125. Valid Palindrome

## Problem Description
A phrase is a **palindrome** if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a palindrome, or* `false` *otherwise*.

[LeetCode Problem Link](https://leetcode.com/problems/valid-palindrome/)

---

## 1. Algorithmic Principle: Inward Filtered Convergence

- Rather than allocating a sanitized string copy ($O(N)$ memory), use two indices:
  - `left = 0`, `right = s.length() - 1`
- Advance `left` until it points to an alphanumeric character (`Character.isLetterOrDigit`).
- Retreat `right` until it points to an alphanumeric character.
- Compare lowercase representations: if mismatch, return `false`.
- Increment `left++`, decrement `right--` until pointers cross.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ with a single pass over $s$.
- **Space Complexity:** $O(1)$ in-place auxiliary memory.
