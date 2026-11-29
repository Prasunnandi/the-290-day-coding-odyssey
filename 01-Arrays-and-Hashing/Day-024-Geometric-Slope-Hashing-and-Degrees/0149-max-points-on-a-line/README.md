# 0149. Max Points on a Line

## Problem Description
Given an array of `points` where `points[i] = [xi, yi]` represents a point on the **X-Y** plane, return *the maximum number of points that lie on the same straight line*.

[LeetCode Problem Link](https://leetcode.com/problems/max-points-on-a-line/)

---

## 1. Algorithmic Principle: Exact Coprime Slope Representation

- Computing floating-point slopes $m = \frac{\Delta y}{\Delta x}$ suffers from precision loss, rounding issues, and $+0.0$ vs $-0.0$ distinctions.
- To represent lines with 100% mathematical precision:
  1. Fix point $i$ as anchor $(x_i, y_i)$.
  2. For every $j > i$, calculate $\Delta x = x_j - x_i$ and $\Delta y = y_j - y_i$.
  3. Divide both by $g = \gcd(|\Delta x|, |\Delta y|)$ to obtain coprime integer components.
  4. Enforce canonical orientation: if $\Delta x < 0$ or ($\Delta x == 0$ and $\Delta y < 0$), multiply both by $-1$.
  5. The resulting reduced pair $(\Delta x, \Delta y)$ uniquely identifies the slope direction.
  6. Track slope frequencies for anchor $i$; maximum frequency $+ 1$ (including anchor $i$) gives the maximum collinear set containing point $i$.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N^2 \log(\text{range}))$ where $N \le 300$ and GCD computation takes $O(\log(\text{range}))$. Runs well under 20ms in both Python and Java.
- **Space Complexity:** $O(N)$ auxiliary space per anchor point to store slope frequencies.
