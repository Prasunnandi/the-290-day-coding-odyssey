# 0066. Plus One

## Problem Description
You are given a **large integer** represented as an integer array `digits`, where each `digits[i]` is the $i^{\text{th}}$ digit of the integer. The digits are ordered from most significant to least significant in left-to-right order. The large integer does not contain any leading `0`'s.

Increment the large integer by one and return *the resulting array of digits*.

[LeetCode Problem Link](https://leetcode.com/problems/plus-one/)

---

## 1. Algorithmic Principle: Early-Exit Carry Propagation

- Traverse digits in reverse order starting from `i = n - 1`:
  - If `digits[i] < 9`:
    - Increment `digits[i]++`
    - Return `digits` immediately. Carry is absorbed!
  - If `digits[i] == 9`:
    - Set `digits[i] = 0` and continue propagating carry to `i - 1`.
- If the loop finishes without returning, all $n$ digits were 9 (e.g. $999 \rightarrow 1000$).
  - Allocate a new array of length $n + 1$ with leading digit $1$ and zeroes in all other positions.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ worst-case (all 9s), $O(1)$ best-case (last digit $< 9$).
- **Space Complexity:** $O(1)$ in-place auxiliary space; $O(N)$ only if length expands by 1.
