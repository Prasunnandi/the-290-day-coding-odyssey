# 0845. Longest Mountain in Array

## Problem Description
You may recall that an array `arr` is a **mountain array** if and only if:
- `arr.length >= 3`
- There exists some index `i` (`0 < i < arr.length - 1`) such that:
  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

Given an integer array `arr`, return *the length of the longest subarray, which is a mountain*. Return `0` if there is no mountain subarray.

[LeetCode Problem Link](https://leetcode.com/problems/longest-mountain-in-array/)

---

## 1. Approaches Evolution: Two-Pass DP $\to$ Base-to-End Two Pointers

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Peak-Centered Expansion** | Treat every local peak `arr[i-1] < arr[i] > arr[i+1]` as center and expand left/right. | $O(N)$ | $O(1)$ | Requires nested backward + forward scans per peak. |
| **Two-Pass DP Arrays** | Compute `up[i]` (left->right) and `down[i]` (right->left) streak arrays. | $O(N)$ | $O(N)$ | Allocates two $O(N)$ auxiliary arrays. |
| **Optimal Base-to-End Scan** | Anchor `base`, climb uphill to peak, descend downhill to valley `end`, reset `base = max(end, base + 1)`. | $O(N)$ | $O(1)$ | Single forward pass; handles plateaus and shared valleys naturally. |

---

## 2. Mermaid Control Flow

```mermaid
flowchart TD
    A["base = 0, longest = 0"] --> B{"base < N ?"}
    B -- No --> C["Return longest"]
    B -- Yes --> D["end = base<br/>Can climb arr[end] < arr[end+1]?"]
    D -- Yes --> E["Climb uphill to peak<br/>Can descend arr[end] > arr[end+1]?"]
    E -- Yes --> F["Descend downhill to valley<br/>longest = max(longest, end - base + 1)"]
    E -- No --> G["Plateau or boundary reached"]
    D -- No --> G
    F --> H["base = max(end, base + 1)"]
    G --> H
    H --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because `end` never moves backward and shared endpoints are inspected at most twice.
- **Space Complexity:** $O(1)$ constant auxiliary memory.
