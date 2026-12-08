# 2958. Length of Longest Subarray With at Most K Frequency

## Problem Description
You are given an integer array `nums` and an integer `k`.
The **frequency** of an element `x` is the number of times it occurs in an array.
An array is called **good** if the frequency of each element in this array is **less than or equal to** `k`.

Return *the length of the **longest good** subarray of* `nums`.

[LeetCode Problem Link](https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/)

---

## 1. Approaches Evolution: Brute Force $\to$ Per-Key Cap Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ subarrays tracking frequency counts. | $O(N^2)$ | $O(N)$ | Quadratic TLE. |
| **Optimal Sliding Window** | Expand `right`, shrink `left` solely while `freq[nums[right]] > k`. | $O(N)$ | $O(N)$ | Since `nums[right]` is the only element incremented, no other key can exceed `k`. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["freq = {}, left = 0, maxLen = 0"] --> B["Expand right: freq[nums[right]]++"]
    B --> C{"freq[nums[right]] > k ?"}
    C -- Yes --> D["freq[nums[left]]--, left++"]
    D --> C
    C -- No --> E["maxLen = max(maxLen, right - left + 1)"]
    E --> F{"More items?"}
    F -- Yes --> B
    F -- No --> G["Return maxLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear amortized two-pointer scan.
- **Space Complexity:** $O(N)$ for frequency dictionary.
