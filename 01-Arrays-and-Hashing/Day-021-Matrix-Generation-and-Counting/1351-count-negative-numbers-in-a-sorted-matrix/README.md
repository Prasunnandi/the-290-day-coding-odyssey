# 1351. Count Negative Numbers in a Sorted Matrix

## Problem Description
Given an `m x n` matrix `grid` which is sorted in non-increasing order both row-wise and column-wise, return the number of negative numbers in `grid`.

[LeetCode Problem Link](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)

---

## 1. Algorithmic Principle: Staircase Monotonic Elimination

- **Brute Force:** Scan all cells $\implies O(M \times N)$.
- **Binary Search per Row:** Binary search first negative in each row $\implies O(M \log N)$.
- **Optimal Staircase ($O(M + N)$):**
  - Start at the bottom-left corner `(row = m - 1, col = 0)`.
  - If `grid[row][col] < 0`:
    - Because the row is sorted in non-increasing order, every cell from `col` to `n - 1` in this row must be $< 0$.
    - Add `(n - col)` to the running count.
    - Decrement `row--` to inspect the row above.
  - If `grid[row][col] >= 0`:
    - All elements above in this column are even larger (non-negative).
    - Advance rightward: `col++`.

---

## 2. Mermaid Flowchart

```mermaid
flowchart TD
    A["Initialize row = m - 1, col = 0, count = 0"] --> B{"row >= 0 and col < n ?"}
    B -- No --> C["Return count"]
    B -- Yes --> D{"grid[row][col] < 0 ?"}
    D -- Yes --> E["count += (n - col)<br/>row-- (climb up)"]
    D -- No --> F["col++ (step right)"]
    E --> B
    F --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(M + N)$ since `row` decrements at most $M$ times and `col` increments at most $N$ times.
- **Space Complexity:** $O(1)$ auxiliary space.
