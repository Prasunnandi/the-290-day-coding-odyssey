# 0015. 3Sum

## Problem Description
Given an integer array `nums`, return all the triplets `[nums[i], nums[j], nums[k]]` such that `i != j`, `i != k`, and `j != k`, and `nums[i] + nums[j] + nums[k] == 0`.

Notice that the solution set must not contain duplicate triplets.

[LeetCode Problem Link](https://leetcode.com/problems/3sum/)

---

## 1. Algorithmic Principle: Sorted Dual-Pointer Deduplication

1. Sort array `nums` in ascending order ($O(N \log N)$).
2. Fix outer anchor $i$ from $0$ to $N - 3$:
   - If `nums[i] > 0`, terminate early because subsequent elements are $\ge nums[i] > 0$, making a 0 sum impossible.
   - If $i > 0$ and `nums[i] == nums[i - 1]`, skip to prevent duplicate triplet sets.
3. Establish two pointers: `left = i + 1`, `right = N - 1`.
4. While `left < right`:
   - If $nums[i] + nums[left] + nums[right] == 0$:
     - Record `[nums[i], nums[left], nums[right]]`.
     - Advance `left++` and retreat `right--`.
     - Skip identical duplicate values at both `left` and `right`.
   - If sum $< 0$: advance `left++`.
   - If sum $> 0$: retreat `right--`.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N^2)$ due to $N$ iterations each performing an $O(N)$ two-pointer scan.
- **Space Complexity:** $O(1)$ auxiliary memory (ignoring output and sorting stack).
