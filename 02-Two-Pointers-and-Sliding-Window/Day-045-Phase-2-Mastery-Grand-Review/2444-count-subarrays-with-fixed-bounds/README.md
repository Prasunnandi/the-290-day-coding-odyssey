# 2444. Count Subarrays With Fixed Bounds

## Problem Description
You are given an integer array `nums` and two integers `minK` and `maxK`.

A **fixed-bound subarray** of `nums` is a subarray that satisfies the following conditions:
- The **minimum** value in the subarray is equal to `minK`.
- The **maximum** value in the subarray is equal to `maxK`.

Return *the **number** of fixed-bound subarrays*.

[LeetCode Problem Link](https://leetcode.com/problems/count-subarrays-with-fixed-bounds/)

---

## 1. Approaches Evolution: Brute Force $\to$ Three-Barrier Position Tracking

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ pairs tracking running min/max. | $O(N^2)$ | $O(1)$ | Quadratic TLE. |
| **Optimal Three-Barrier** | Maintain `badIdx` (`< minK` or `> maxK`), `lastMin`, and `lastMax`. | $O(N)$ | $O(1)$ | For right endpoint `i`, valid starts span `(badIdx, min(lastMin, lastMax)]`! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["badIdx = -1, lastMin = -1, lastMax = -1, total = 0"] --> B["Loop i, val over nums"]
    B --> C["If out-of-bounds: badIdx = i<br/>If val == minK: lastMin = i<br/>If val == maxK: lastMax = i"]
    C --> D["limit = min(lastMin, lastMax)"]
    D --> E{"limit > badIdx ?"}
    E -- Yes --> F["total += limit - badIdx"]
    E -- No --> G["Add 0"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single linear pass.
- **Space Complexity:** $O(1)$ constant auxiliary registers (`long` accumulator for up to $5 \times 10^9$ subarrays).
