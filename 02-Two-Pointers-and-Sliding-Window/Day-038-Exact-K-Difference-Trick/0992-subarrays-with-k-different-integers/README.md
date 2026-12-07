# 0992. Subarrays with K Different Integers

## Problem Description
Given an integer array `nums` and an integer `k`, return *the number of **good subarrays** of* `nums`.

A **good array** is an array where the number of different integers in that array is **exactly** `k`.

[LeetCode Problem Link](https://leetcode.com/problems/subarrays-with-k-different-integers/)

---

## 1. Approaches Evolution: Brute Force $\to$ Exact-K via `AtMost(K) - AtMost(K - 1)`

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Enumerate all $O(N^2)$ pairs `[i .. j]` tracking distinct counts in a Set. | $O(N^2)$ | $O(K)$ | TLE on $N = 2 \times 10^4$. |
| **Optimal Exact-K Trick** | Compute `atMost(K) - atMost(K - 1)` where each `atMost` runs standard sliding window. | $O(N)$ | $O(K)$ | Converts non-monotonic exact matching into two monotonic sweeps. |

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["Call atMost(nums, k) and atMost(nums, k - 1)"] --> B["Inside atMost(limit):<br/>Expand right, increment freq[nums[right]]"]
    B --> C{"len(freq) > limit ?"}
    C -- Yes --> D["Decrement freq[nums[left]]<br/>Delete if 0, left++"]
    D --> C
    C -- No --> E["count += (right - left + 1)"]
    E --> F{"More elements?"}
    F -- Yes --> B
    F -- No --> G["Return atMost(k) - atMost(k - 1)"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ across two sliding-window passes.
- **Space Complexity:** $O(K)$ storing at most $K + 1$ distinct keys in the map.
