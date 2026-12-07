# 0930. Binary Subarrays With Sum

## Problem Description
Given a binary array `nums` and an integer `goal`, return *the number of non-empty **subarrays** with a sum* `goal`.

[LeetCode Problem Link](https://leetcode.com/problems/binary-subarrays-with-sum/)

---

## 1. Approaches Evolution: Prefix Hash Map $\to$ $O(1)$-Space `AtMost` Difference

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Nested sum over `[i .. j]`. | $O(N^2)$ | $O(1)$ | Quadratic runtime. |
| **Prefix Sum Hash Map** | Map running prefix sums (`counts[curr - goal]`). | $O(N)$ | $O(N)$ | Requires linear hash map storage. |
| **Optimal `AtMost` Trick** | Return `atMostSum(goal) - atMostSum(goal - 1)` guarding `target < 0 -> 0`. | $O(N)$ | $O(1)$ | Works because all `nums[i] >= 0`; achieves zero extra memory! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Exact(goal) = atMost(goal) - atMost(goal - 1)"] --> B{"target < 0 ?"}
    B -- Yes --> C["Return 0 immediately (goal == 0 case)"]
    B -- No --> D["Loop right: currSum += nums[right]"]
    D --> E{"currSum > target ?"}
    E -- Yes --> F["currSum -= nums[left], left++"]
    F --> E
    E -- No --> G["total += (right - left + 1)"]
    G --> H{"More elements?"}
    H -- Yes --> D
    H -- No --> I["Return total"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ across two sliding-window passes.
- **Space Complexity:** $O(1)$ strictly in-place registers.
