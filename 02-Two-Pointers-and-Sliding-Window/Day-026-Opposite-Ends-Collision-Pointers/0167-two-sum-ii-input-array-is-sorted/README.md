# 0167. Two Sum II - Input Array Is Sorted

## Problem Description
Given a **1-indexed** array of integers `numbers` that is already **sorted in non-decreasing order**, find two numbers such that they add up to a specific `target` number.

Return *the indices of the two numbers,* `index1` *and* `index2`, *added by one as an integer array* `[index1, index2]` *of length 2*.

Your solution must use only constant extra space.

[LeetCode Problem Link](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

---

## 1. Algorithmic Principle: Two-Pointer Search Space Reduction

- Since the array is sorted, `numbers[left]` is monotonically increasing as `left` increases, and `numbers[right]` is monotonically decreasing as `right` decreases.
- Initialize `left = 0, right = n - 1`.
- If `numbers[left] + numbers[right] < target`:
  - `numbers[left]` is too small to reach `target` even with the largest available value `numbers[right]`.
  - Discard `left` $\implies$ `left++`.
- If `numbers[left] + numbers[right] > target`:
  - `numbers[right]` is too large to reach `target` even with the smallest available value `numbers[left]`.
  - Discard `right` $\implies$ `right--`.
- Exactly one solution exists; termination is guaranteed in at most $N$ iterations.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ with at most $N$ pointer movements.
- **Space Complexity:** $O(1)$ constant extra space.
