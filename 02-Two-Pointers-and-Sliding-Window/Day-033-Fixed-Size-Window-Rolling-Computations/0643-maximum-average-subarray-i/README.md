# 0643. Maximum Average Subarray I

## Problem Description
You are given an integer array `nums` consisting of `n` elements, and an integer `k`.

Find a contiguous subarray whose **length is equal to** `k` that has the maximum average value and return *this value*.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-average-subarray-i/)

---

## 1. Approaches Evolution: Brute Force $\to$ Prefix Sums $\to$ Rolling Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Sum every length-`k` slice `[i .. i+k-1]` independently. | $O(N \cdot k)$ | $O(1)$ | Recomputes `k - 1` overlapping numbers repeatedly. |
| **Prefix Sum Array** | Build cumulative array `pref`, evaluate `pref[i] - pref[i - k]`. | $O(N)$ | $O(N)$ | Unnecessary memory allocation. |
| **Optimal Sliding Window** | Initialize sum of first `k` items; add `nums[i]` and subtract `nums[i - k]`. | $O(N)$ | $O(1)$ | Single pass, constant registers, single float division at end. |

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["Compute initial sum of nums[0 .. k - 1]<br/>maxSum = windowSum"] --> B["Loop i from k to N - 1"]
    B --> C["windowSum += nums[i] - nums[i - k]"]
    C --> D["maxSum = max(maxSum, windowSum)"]
    D --> E{"More elements?"}
    E -- Yes --> B
    E -- No --> F["Return maxSum / k"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ with $O(1)$ update per element.
- **Space Complexity:** $O(1)$ auxiliary registers (`long` accumulator avoids overflow).
