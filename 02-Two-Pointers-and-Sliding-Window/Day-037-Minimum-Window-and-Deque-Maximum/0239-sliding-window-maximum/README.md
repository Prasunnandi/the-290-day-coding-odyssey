# 0239. Sliding Window Maximum

## Problem Description
You are given an array of integers `nums`, there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position.

Return *the max sliding window*.

[LeetCode Problem Link](https://leetcode.com/problems/sliding-window-maximum/)

---

## 1. Approaches Evolution: Brute Force $\to$ Max-Heap $\to$ Monotonic Deque

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Scan max across each `k`-slice. | $O(N \cdot k)$ | $O(1)$ aux | Time limit exceeded when $k = 50000$. |
| **Max-Heap (Lazy Pop)** | Push `(val, idx)`, pop stale top while `idx <= i - k`. | $O(N \log N)$ | $O(N)$ | Extra heap insertion log factor. |
| **Optimal Monotonic Deque** | Keep deque of indices strictly decreasing by value; pop expired front & weaker backs. | $O(N)$ | $O(k)$ | Each element pushed/popped at most once $\implies$ true $O(N)$ time! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Loop i from 0 to N - 1"] --> B{"dq not empty AND dq.front <= i - k ?"}
    B -- Yes --> C["Pop expired front index"]
    B -- No --> D{"dq not empty AND nums[dq.back] <= nums[i] ?"}
    C --> D
    D -- Yes --> E["Pop weaker back index"]
    E --> D
    D -- No --> F["Push i to back of dq"]
    F --> G{"i >= k - 1 ?"}
    G -- Yes --> H["Record nums[dq.front]"]
    G -- No --> I["Next i"]
    H --> I
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized linear time across all pushes and pops.
- **Space Complexity:** $O(k)$ maximum elements retained in `dq`.
