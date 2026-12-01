# 0986. Interval List Intersections

## Problem Description
You are given two lists of closed intervals, `firstList` and `secondList`, where `firstList[i] = [start_i, end_i]` and `secondList[j] = [start_j, end_j]`. Each list of intervals is pairwise **disjoint** and in **sorted order**.

Return *the intersection of these two interval lists*.

[LeetCode Problem Link](https://leetcode.com/problems/interval-list-intersections/)

---

## 1. Approaches Evolution: Brute Force $\to$ Lockstep Two Pointers

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Compare every pair `(A[i], B[j])` for intersection. | $O(M \cdot N)$ | $O(1)$ aux | Ignores sorted disjoint ordering. |
| **Optimal Lockstep Scan** | Advance whichever interval ends first after testing `max(starts) <= min(ends)`. | $O(M + N)$ | $O(1)$ aux | Discards exhausted intervals permanently in $O(1)$. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["i = 0, j = 0"] --> B{"i < M and j < N ?"}
    B -- No --> C["Return intersections"]
    B -- Yes --> D["lo = max(A[i].start, B[j].start)<br/>hi = min(A[i].end, B[j].end)"]
    D --> E{"lo <= hi ?"}
    E -- Yes --> F["Append [lo, hi]"]
    E -- No --> G["No overlap"]
    F --> H{"A[i].end < B[j].end ?"}
    G --> H
    H -- Yes --> I["i++"]
    H -- No --> J["j++"]
    I --> B
    J --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(M + N)$ since every iteration advances either `i` or `j`.
- **Space Complexity:** $O(1)$ auxiliary memory excluding the output array.
