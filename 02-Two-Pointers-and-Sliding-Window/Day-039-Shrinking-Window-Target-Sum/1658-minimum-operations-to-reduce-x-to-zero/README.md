# 1658. Minimum Operations to Reduce X to Zero

## Problem Description
You are given an integer array `nums` and an integer `x`. In one operation, you can either remove the leftmost or the rightmost element from the array `nums` and subtract its value from `x`. Note that this **modifies** the array for future operations.

Return *the **minimum number** of operations to reduce* `x` *to **exactly*** `0` *if it is possible, otherwise, return* `-1`.

[LeetCode Problem Link](https://leetcode.com/problems/minimum-operations-to-reduce-x-to-zero/)

---

## 1. Approaches Evolution: Recursion $\to$ Prefix Map $\to$ Complement Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force Recursion** | Try left vs right branch recursively with remaining `x`. | $O(2^N)$ | $O(N)$ | Exponential time limit exceeded. |
| **Prefix + Suffix Map** | Hash every prefix sum; scan suffixes for `x - suffixSum`. | $O(N)$ | $O(N)$ | Extra hash map allocation. |
| **Optimal Complement Window** | Find longest middle subarray with sum `sum(nums) - x` via sliding window. | $O(N)$ | $O(1)$ | Works in $O(1)$ space because all elements `nums[i] >= 1` guarantee monotonicity! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["target = sum(nums) - x"] --> B{"target < 0 ?"}
    B -- Yes --> C["Return -1"]
    B -- No --> D{"target == 0 ?"}
    D -- Yes --> E["Return N"]
    D -- No --> F["Slide right: currSum += nums[right]"]
    F --> G{"currSum > target ?"}
    G -- Yes --> H["currSum -= nums[left], left++"]
    H --> G
    G -- No --> I{"currSum == target ?"}
    I -- Yes --> J["maxMid = max(maxMid, right - left + 1)"]
    I -- No --> K{"More items?"}
    J --> K
    K -- Yes --> F
    K -- No --> L["Return N - maxMid (or -1)"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single linear two-pointer sweep.
- **Space Complexity:** $O(1)$ constant auxiliary registers.
