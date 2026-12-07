# 2461. Maximum Sum of Distinct Subarrays With Length K

## Problem Description
You are given an integer array `nums` and an integer `k`. Find the maximum subarray sum of all the subarrays of `nums` that meet the following conditions:
- The length of the subarray is `k`, and
- All the elements of the subarray are **distinct**.

Return *the maximum subarray sum of all the subarrays that meet the conditions*. If no subarray meets the conditions, return `0`.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/)

---

## 1. Approaches Evolution: Brute Force $\to$ Fixed-K Map + 64-Bit Rolling Sum

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Slice each length-`k` window, build a `Set`, sum if `len == k`. | $O(N \cdot k)$ | $O(k)$ | Fails on $N = 10^5, k = 5 \times 10^4$. |
| **Optimal Fixed-K Window** | Roll 64-bit `currSum` and `freq` map (`len(freq) == k` implies all unique!). | $O(N)$ | $O(k)$ | Amortized $O(1)$ per step; uses `long` for $10^{10}$ max sum. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["currSum = 0, maxSum = 0, freq = {}"] --> B["Loop right from 0 to N - 1"]
    B --> C["currSum += nums[right]<br/>freq[nums[right]]++"]
    C --> D{"right >= k ?"}
    D -- Yes --> E["Evict nums[right - k] from currSum & freq<br/>Delete key if count == 0"]
    D -- No --> F{"right >= k - 1 AND len(freq) == k ?"}
    E --> F
    F -- Yes --> G["maxSum = max(maxSum, currSum)"]
    F -- No --> H["Next right"]
    G --> H
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear single scan.
- **Space Complexity:** $O(k)$ storing at most $k$ entries in `freq`.
