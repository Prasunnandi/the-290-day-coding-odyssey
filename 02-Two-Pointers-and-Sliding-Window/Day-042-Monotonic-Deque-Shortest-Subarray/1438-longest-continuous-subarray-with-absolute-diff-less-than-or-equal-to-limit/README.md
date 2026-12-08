# 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit

## Problem Description
Given an array of integers `nums` and an integer `limit`, return the size of the longest **non-empty** subarray such that the absolute difference between any two elements of this subarray is less than or equal to `limit`.

[LeetCode Problem Link](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)

---

## 1. Approaches Evolution: TreeMap ($O(N \log N)$) $\to$ Dual Monotonic Deques ($O(N)$)

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ subarrays tracking min & max. | $O(N^2)$ | $O(1)$ | Quadratic runtime. |
| **Balanced TreeMap / Heaps** | Query `lastKey - firstKey <= limit` dynamically. | $O(N \log N)$ | $O(N)$ | Logarithmic tree balancing overhead. |
| **Optimal Dual Deques** | Maintain `maxDq` (decreasing) + `minDq` (increasing); contract `left` when `max - min > limit`. | $O(N)$ | $O(N)$ | Linear amortized time; zero tree allocations. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Expand right: update maxDq and minDq"] --> B{"nums[maxDq[0]] - nums[minDq[0]] > limit ?"}
    B -- Yes --> C["left++<br/>Evict expired maxDq[0] / minDq[0] < left"]
    C --> B
    B -- No --> D["maxLen = max(maxLen, right - left + 1)"]
    D --> E{"More elements?"}
    E -- Yes --> A
    E -- No --> F["Return maxLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ across both monotonic deques.
- **Space Complexity:** $O(N)$ worst-case deque storage.
