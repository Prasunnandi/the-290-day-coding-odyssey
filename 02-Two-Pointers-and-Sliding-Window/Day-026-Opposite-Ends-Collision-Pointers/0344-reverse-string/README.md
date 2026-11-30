# 0344. Reverse String

## Problem Description
Write a function that reverses a string. The input string is given as an array of characters `s`.

You must do this by modifying the input array in-place with $O(1)$ extra memory.

[LeetCode Problem Link](https://leetcode.com/problems/reverse-string/)

---

## 1. Algorithmic Principle: Symmetrical Boundary Swapping

- Maintain two collision pointers:
  - `left = 0`, `right = s.length - 1`
- In each step:
  - Swap `s[left]` and `s[right]`
  - Advance `left++`, retreat `right--`
- Terminate when `left >= right`. Exactly $\lfloor N / 2 \rfloor$ swaps executed.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ with $N/2$ swaps.
- **Space Complexity:** $O(1)$ strictly in-place.
