# 0611. Valid Triangle Number

## Problem Description
Given an integer array `nums`, return *the number of triplets chosen from the array that can make triangles if we take them as side lengths of a triangle*.

[LeetCode Problem Link](https://leetcode.com/problems/valid-triangle-number/)

---

## 1. Approaches Evolution: $O(N^3)$ Triple Loop $\to$ Largest-Side Pointers

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^3)$ triplets `(i, j, k)` for `a + b > c`, `a + c > b`, `b + c > a`. | $O(N^3)$ | $O(1)$ | Too slow for $N = 1000$. |
| **Sort + Binary Search** | Fix `(i, j)`, binary search largest `k` with `nums[i] + nums[j] > nums[k]`. | $O(N^2 \log N)$ | $O(1)$ | Extra logarithmic factor. |
| **Optimal Largest-Side Scan** | Fix longest side `k` from `n - 1` down to `2`; sweep `left < right` counting `(right - left)`. | $O(N^2)$ | $O(1)$ aux | Pure quadratic linear sweeps; handles `0`-length sides natively. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Sort nums ascending"] --> B["Loop k from N - 1 down to 2"]
    B --> C["left = 0, right = k - 1"]
    C --> D{"left < right ?"}
    D -- No --> E{"More k?"}
    E -- Yes --> B
    E -- No --> F["Return count"]
    D -- Yes --> G{"nums[left] + nums[right] > nums[k] ?"}
    G -- Yes --> H["count += (right - left)<br/>right--"]
    G -- No --> I["left++"]
    H --> D
    I --> D
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N^2)$ from $N - 2$ outer anchors each driving an $O(N)$ converging pointer loop.
- **Space Complexity:** $O(1)$ auxiliary variables (beyond in-place sort stack).
