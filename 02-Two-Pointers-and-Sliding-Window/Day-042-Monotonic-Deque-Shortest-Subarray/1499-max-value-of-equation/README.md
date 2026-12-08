# 1499. Max Value of Equation

## Problem Description
You are given an array `points` containing the coordinates of points on a 2D plane, sorted by the x-values, where `points[i] = [xi, yi]` such that `xi < xj` for all `1 <= i < j <= points.length`. You are also given an integer `k`.

Return *the maximum value of the equation* `yi + yj + |xi - xj|` where `|xi - xj| <= k` and `1 <= i < j <= points.length`.

[LeetCode Problem Link](https://leetcode.com/problems/max-value-of-equation/)

---

## 1. Approaches Evolution: $O(N^2)$ Pairs $\to$ Max-Heap $\to$ Monotonic Decreasing Deque

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all valid pairs with `xj - xi <= k`. | $O(N^2)$ | $O(1)$ | Quadratic TLE. |
| **Max-Heap `(y_i - x_i, x_i)`** | Lazy-pop expired roots (`xj - xi > k`), pick top. | $O(N \log N)$ | $O(N)$ | Heap insertion log overhead. |
| **Optimal Decreasing Deque** | Factor equation as `(xj + yj) + (yi - xi)`; maintain decreasing `(y - x)` indices. | $O(N)$ | $O(N)$ | True linear time across all points! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Loop j, (xj, yj) over sorted points"] --> B{"dq not empty AND xj - x[dq[0]] > k ?"}
    B -- Yes --> C["dq.popleft() (Out of range)"]
    C --> B
    B -- No --> D{"dq not empty ?"}
    D -- Yes --> E["maxVal = max(maxVal, xj + yj + y[dq[0]] - x[dq[0]])"]
    D -- No --> F["Keep maxVal"]
    E --> G{"dq not empty AND y[dq[-1]] - x[dq[-1]] <= yj - xj ?"}
    F --> G
    G -- Yes --> H["dq.pop() (Dominated)"]
    H --> G
    G -- No --> I["dq.append(j)"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized single pass.
- **Space Complexity:** $O(N)$ for the monotonic index deque.
