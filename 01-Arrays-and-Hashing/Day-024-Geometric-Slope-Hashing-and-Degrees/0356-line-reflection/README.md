# 0356. Line Reflection

## Problem Description
Given `n` points on a 2D plane, find if there is such a line parallel to the **Y-axis** that reflects the given points symmetrically.

In other words, answer whether after reflecting all the points across the line, the original set of points remains identical.

**Note:** There can be duplicate points in the input.

[LeetCode Problem Link](https://leetcode.com/problems/line-reflection/)

---

## 1. Algorithmic Principle: Target Reflection Coordinate Invariant

- If a vertical reflection line $x = c$ exists:
  - The minimum $x$-coordinate $x_{\min}$ must reflect to the maximum $x$-coordinate $x_{\max}$.
  - Hence, the axis of symmetry must be $c = \frac{x_{\min} + x_{\max}}{2}$.
  - For any point $(x, y)$, its mirror reflection across $x = c$ is $(2c - x, y) = (x_{\min} + x_{\max} - x, y)$.
- Let doubled target sum be $S = x_{\min} + x_{\max}$.
- Algorithm:
  1. Find $x_{\min}$ and $x_{\max}$ in $O(N)$ time.
  2. Insert all unique $(x, y)$ coordinates into a hash set.
  3. For every $(x, y)$ in the set, verify that $(S - x, y)$ is also in the set.
  4. If any reflection is missing, return `false`. Otherwise, return `true`.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ linear time to compute extremes, build the set, and query reflections.
- **Space Complexity:** $O(N)$ to store the set of unique points.
