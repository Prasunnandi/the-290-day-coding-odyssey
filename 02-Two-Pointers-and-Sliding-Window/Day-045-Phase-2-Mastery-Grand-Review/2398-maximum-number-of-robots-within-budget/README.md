# 2398. Maximum Number of Robots Within Budget

## Problem Description
You have `n` robots. You are given two **0-indexed** integer arrays, `chargeTimes` and `runningCosts`, both of length `n`. The $i^{\text{th}}$ robot costs `chargeTimes[i]` units to charge and costs `runningCosts[i]` units to run. You are also given an integer `budget`.

The **total cost** of running `k` chosen robots is equal to `max(chargeTimes) + k * sum(runningCosts)`, where `max(chargeTimes)` is the largest charge cost among the `k` robots and `sum(runningCosts)` is the sum of running costs among the `k` robots.

Return *the **maximum** number of **consecutive** robots you can run such that the total cost **does not exceed*** `budget`.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-number-of-robots-within-budget/)

---

## 1. Approaches Evolution: Binary Search + Deque $\to$ Single-Pass Sliding Deque

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Evaluate all $O(N^2)$ windows. | $O(N^2)$ | $O(1)$ | Quadratic TLE. |
| **Binary Search on `k`** | Binary search window size `k` using fixed-window monotonic deque. | $O(N \log N)$ | $O(N)$ | Extra log factor over binary search. |
| **Optimal Sliding Deque** | Dynamically grow `right`, maintain monotonic max deque + `runningSum`, contract `left` while over budget. | $O(N)$ | $O(N)$ | Cost is monotonically increasing with window size $\implies$ pure linear scan! |

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["Maintain decreasing deque dq & runningSum"] --> B["Expand right: update dq & runningSum"]
    B --> C{"left <= right AND<br/>chargeTimes[dq[0]] + (r - l + 1)*runningSum > budget ?"}
    C -- Yes --> D["runningSum -= runningCosts[left], left++<br/>Pop front dq[0] if < left"]
    D --> C
    C -- No --> E["maxRobots = max(maxRobots, right - left + 1)"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized single pass across `left`, `right`, and `dq`.
- **Space Complexity:** $O(N)$ worst-case deque indices.
