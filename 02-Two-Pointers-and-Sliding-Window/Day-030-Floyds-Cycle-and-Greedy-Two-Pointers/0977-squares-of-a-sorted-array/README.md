# 0977. Squares of a Sorted Array

## Problem Description
Given an integer array `nums` sorted in **non-decreasing** order, return *an array of the squares of each number sorted in non-decreasing order*.

**Follow up:** Squaring each element and sorting the new array is very trivial, could you find an $O(N)$ solution using a different approach?

[LeetCode Problem Link](https://leetcode.com/problems/squares-of-a-sorted-array/)

---

## 1. Approaches Evolution: Sort $\to$ Two-Pointer Reverse Fill

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Square every element and run comparison sort. | $O(N \log N)$ | $O(N)$ | Fails $O(N)$ follow-up requirement. |
| **Split at Zero** | Binary search zero boundary, merge inward toward ends. | $O(N)$ | $O(N)$ | Requires extra index boundary handling. |
| **Optimal Reverse-Fill** | Compare squared endpoints `left` & `right`, fill `result` from index `N - 1` down to `0`. | $O(N)$ | $O(N)$ out | Single clean loop; zero special cases for all-negative/all-positive inputs. |

---

## 2. Visual Workflow

```mermaid
flowchart TD
    A["left = 0, right = N - 1, write = N - 1"] --> B{"left <= right ?"}
    B -- No --> C["Return result"]
    B -- Yes --> D{"nums[left]^2 > nums[right]^2 ?"}
    D -- Yes --> E["result[write] = nums[left]^2<br/>left++"]
    D -- No --> F["result[write] = nums[right]^2<br/>right--"]
    E --> G["write--"]
    F --> G
    G --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single converging pass.
- **Space Complexity:** $O(N)$ for the returned array ($O(1)$ auxiliary variables).
