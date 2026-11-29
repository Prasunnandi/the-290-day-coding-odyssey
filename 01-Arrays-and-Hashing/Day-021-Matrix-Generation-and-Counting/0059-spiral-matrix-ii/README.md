# 0059. Spiral Matrix II

## Problem Description
Given a positive integer `n`, generate an `n x n` `matrix` filled with elements from `1` to `n^2` in spiral order.

[LeetCode Problem Link](https://leetcode.com/problems/spiral-matrix-ii/)

---

## 1. Algorithmic Principle: 4-Boundary Layer Contraction

Rather than tracking 4 separate direction vectors with coordinate collision detection, we decompose spiral traversal into concentric rectangular perimeters:
- Define boundaries:
  - `top = 0`, `bottom = n - 1`
  - `left = 0`, `right = n - 1`
- While `val <= n * n`:
  1. Fill top row: `matrix[top][col] = val++` for `col` in `[left .. right]`, then increment `top++`.
  2. Fill right column: `matrix[row][right] = val++` for `row` in `[top .. bottom]`, then decrement `right--`.
  3. Fill bottom row: `matrix[bottom][col] = val++` for `col` in `[right .. left]`, then decrement `bottom--`.
  4. Fill left column: `matrix[row][left] = val++` for `row` in `[bottom .. top]`, then increment `left++`.

---

## 2. Mermaid Architecture Diagram

```mermaid
flowchart TD
    A["Initialize top=0, bottom=n-1, left=0, right=n-1, val=1"] --> B{"val <= n*n ?"}
    B -- No --> C["Return matrix"]
    B -- Yes --> D["Sweep Left to Right on top row<br/>top++"]
    D --> E["Sweep Top to Bottom on right col<br/>right--"]
    E --> F{"top <= bottom ?"}
    F -- Yes --> G["Sweep Right to Left on bottom row<br/>bottom--"]
    F -- No --> B
    G --> H{"left <= right ?"}
    H -- Yes --> I["Sweep Bottom to Top on left col<br/>left++"]
    H -- No --> B
    I --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N^2)$ because each cell in the $N \times N$ grid is written exactly once.
- **Space Complexity:** $O(1)$ auxiliary space excluding the allocated output grid of size $N \times N$.
