# 0027. Remove Element

## Problem Description
Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in `nums` **in-place**. The order of the elements may be changed. Then return *the number of elements in* `nums` *which are not equal to* `val`.

[LeetCode Problem Link](https://leetcode.com/problems/remove-element/)

---

## 1. Approaches Evolution: Brute Force $\to$ Write-Optimized Two Pointers

| Approach | Strategy | Time | Space | Memory Writes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Create a new list excluding `val`, copy back into `nums`. | $O(N)$ | $O(N)$ | $N$ writes |
| **Slow/Fast Read-Write** | Copy `nums[read]` to `nums[write]` whenever `nums[read] != val`. | $O(N)$ | $O(1)$ | $N - \text{freq(val)}$ writes |
| **Optimal Sparse Swap** | Swap `nums[left]` with tail `nums[right - 1]` only when `nums[left] == val`. | $O(N)$ | $O(1)$ | Strictly $\text{freq(val)}$ writes! |

### Tradeoff Analysis
Because the problem explicitly permits changing element order, the **Opposite-Ends Sparse Swap** minimizes memory mutations when `val` appears infrequently (e.g., removing 1 element from `[1, 2, 3, ..., 1000000]` triggers only 1 write instead of 999,999 shifts!). Note: when `nums[left]` is overwritten with `nums[right - 1]`, we do **not** increment `left` because the newly swapped value must also be inspected.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Initialize left = 0, right = N"] --> B{"left < right ?"}
    B -- No --> C["Return right"]
    B -- Yes --> D{"nums[left] == val ?"}
    D -- Yes --> E["nums[left] = nums[right - 1]<br/>right--"]
    D -- No --> F["left++"]
    E --> B
    F --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because either `left` increments or `right` decrements on every iteration ($N$ total steps).
- **Space Complexity:** $O(1)$ strictly in-place.
