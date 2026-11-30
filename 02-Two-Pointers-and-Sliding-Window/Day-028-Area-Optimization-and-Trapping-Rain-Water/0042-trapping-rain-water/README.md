# 0042. Trapping Rain Water

## Problem Description
Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.

[LeetCode Problem Link](https://leetcode.com/problems/trapping-rain-water/)

---

## 1. Algorithmic Principle: Dual-Peak Invariant ($O(1)$ Memory)

- Water trapped above position $i$ is:
  $$\text{Water}[i] = \max(0, \min(\text{max\_left}[i], \text{max\_right}[i]) - \text{height}[i])$$
- Rather than precomputing two $O(N)$ arrays:
  - Maintain `left = 0, right = n - 1` with running `left_max` and `right_max`.
  - At each step, compare `height[left]` and `height[right]`:
    - If `height[left] < height[right]`: We know there is an elevation on the right $\ge \text{height}[\text{right}] > \text{height}[\text{left}]$.
    - Thus, `left_max` is the true governing bottleneck for index `left`!
    - Update `left_max` or accumulate `left_max - height[left]`, then advance `left++`.
    - Symmetrically, if `height[right] <= height[left]`, `right_max` is the true bottleneck for index `right`. Accumulate water and retreat `right--`.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ single pass from opposite ends.
- **Space Complexity:** $O(1)$ auxiliary variables.
