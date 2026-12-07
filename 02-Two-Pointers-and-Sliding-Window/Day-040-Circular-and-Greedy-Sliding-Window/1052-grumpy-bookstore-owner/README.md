# 1052. Grumpy Bookstore Owner

## Problem Description
There is a bookstore owner that has a store open for `n` minutes. Every minute, some number of customers enter the store, given as `customers[i]`. On some minutes, the owner is grumpy (`grumpy[i] == 1`), causing customers entering during that minute to be unsatisfied.

The owner knows a secret technique to keep themselves not grumpy for `minutes` consecutive minutes, but can only use it once.

Return *the maximum number of customers that can be satisfied throughout the day*.

[LeetCode Problem Link](https://leetcode.com/problems/grumpy-bookstore-owner/)

---

## 1. Approaches Evolution: Brute Force $\to$ Baseline + Salvage Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Recompute total satisfied customers over all `(N - minutes)` candidate start times. | $O(N \cdot \text{minutes})$ | $O(1)$ | Redundant recomputation. |
| **Optimal Unified Pass** | Accumulate `grumpy[i] == 0` into `baseline`; slide `minutes`-wide window over `grumpy[i] == 1` only. | $O(N)$ | $O(1)$ | Single linear pass; separates baseline completely from variable gain. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["baseline = 0, currSalvaged = 0, maxSalvaged = 0"] --> B["Loop i from 0 to N - 1"]
    B --> C{"grumpy[i] == 0 ?"}
    C -- Yes --> D["baseline += customers[i]"]
    C -- No --> E["currSalvaged += customers[i]"]
    D --> F{"i >= minutes AND grumpy[i - minutes] == 1 ?"}
    E --> F
    F -- Yes --> G["currSalvaged -= customers[i - minutes]"]
    F -- No --> H["maxSalvaged = max(maxSalvaged, currSalvaged)"]
    G --> H
    H --> I{"More minutes?"}
    I -- Yes --> B
    I -- No --> J["Return baseline + maxSalvaged"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single pass.
- **Space Complexity:** $O(1)$ constant auxiliary registers.
