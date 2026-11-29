# 0989. Add to Array-Form of Integer

## Problem Description
The **array-form** of an integer `num` is an array representing its digits in left-to-right order.
- For example, for `num = 1321`, the array form is `[1,3,2,1]`.

Given `num`, the array-form of an integer, and an integer `k`, return *the array-form of the integer* `num + k`.

[LeetCode Problem Link](https://leetcode.com/problems/add-to-array-form-of-integer/)

---

## 1. Algorithmic Principle: Running Carry Ingestion

Instead of maintaining a separate boolean `carry` flag, treat `k` itself as the running carry:
1. Start at the least significant digit index `i = num.length - 1`.
2. While `i >= 0` or `k > 0`:
   - If `i >= 0`: add `num[i]` directly to `k`, and decrement `i--`.
   - Append `k % 10` (the unit digit) to the result list.
   - Advance `k = k / 10`.
3. Reverse the result list to restore most-significant-digit-first ordering.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(\max(N, \log_{10} K))$ where $N$ is array length and $\log_{10} K$ is number of digits in $k$.
- **Space Complexity:** $O(1)$ auxiliary memory excluding output list.
