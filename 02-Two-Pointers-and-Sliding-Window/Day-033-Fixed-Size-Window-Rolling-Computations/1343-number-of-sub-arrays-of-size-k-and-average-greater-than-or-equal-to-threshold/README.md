# 1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold

## Problem Description
Given an array of integers `arr` and two integers `k` and `threshold`, return *the number of sub-arrays of size* `k` *and average greater than or equal to* `threshold`.

[LeetCode Problem Link](https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/)

---

## 1. Approaches Evolution: Brute Force $\to$ Scaled Rolling Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Slice each `arr[i : i+k]`, compute `sum / k >= threshold`. | $O(N \cdot k)$ | $O(1)$ | Redundant additions; repeated float divisions. |
| **Optimal Scaled Window** | Precompute `target = k * threshold`; maintain rolling sum `+= arr[i] - arr[i - k]`. | $O(N)$ | $O(1)$ | Exact integer comparison; zero float rounding error. |

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["targetSum = k * threshold<br/>windowSum = sum(arr[0 .. k-1])"] --> B["count = (windowSum >= targetSum ? 1 : 0)"]
    B --> C["Loop i from k to N - 1"]
    C --> D["windowSum += arr[i] - arr[i - k]"]
    D --> E{"windowSum >= targetSum ?"}
    E -- Yes --> F["count++"]
    E -- No --> G["Keep count"]
    F --> H{"More elements?"}
    G --> H
    H -- Yes --> C
    H -- No --> I["Return count"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear pass.
- **Space Complexity:** $O(1)$ constant auxiliary registers.
