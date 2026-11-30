# 0923. 3Sum With Multiplicity

## Problem Description
Given an integer array `arr`, and an integer `target`, return the number of tuples `(i, j, k)` such that `i < j < k` and `arr[i] + arr[j] + arr[k] == target`.

As the answer can be very large, return it **modulo** $10^9 + 7$.

[LeetCode Problem Link](https://leetcode.com/problems/3sum-with-multiplicity/)

---

## 1. Algorithmic Principle: Value-Space Combinatorics

Given values in range $[0, 100]$:
1. Build a frequency table `count[101]` in $O(N)$ time.
2. Iterate over all ordered value pairs $0 \le x \le y \le 100$.
3. Compute required third value $z = \text{target} - x - y$.
4. Check bounds $y \le z \le 100$ and apply combinatorial multiplication:
   - If $x == y == z$: $\binom{c_x}{3} = \frac{c_x(c_x-1)(c_x-2)}{6}$.
   - If $x == y < z$: $\binom{c_x}{2} \times c_z = \frac{c_x(c_x-1)}{2} \times c_z$.
   - If $x < y == z$: $c_x \times \binom{c_y}{2} = c_x \times \frac{c_y(c_y-1)}{2}$.
   - If $x < y < z$: $c_x \times c_y \times c_z$.
5. Total complexity is strictly $O(N + 101^2)$ which runs in under 5ms.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N + U^2)$ where $U \le 101$.
- **Space Complexity:** $O(U)$ for the frequency table.
