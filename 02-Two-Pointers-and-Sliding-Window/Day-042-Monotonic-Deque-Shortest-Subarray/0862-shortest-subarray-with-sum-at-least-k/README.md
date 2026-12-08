# 0862. Shortest Subarray with Sum at Least K

## Problem Description
Given an integer array `nums` and an integer `k`, return *the length of the shortest non-empty **subarray** of* `nums` *with a sum of at least* `k`. If there is no such **subarray**, return `-1`.

[LeetCode Problem Link](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/)

---

## 1. Approaches Evolution: Brute Force $\to$ Prefix Min-Heap $\to$ Monotonic Prefix Deque

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Compute prefix sums; test all $O(N^2)$ pairs. | $O(N^2)$ | $O(N)$ | Quadratic TLE. |
| **Min-Heap on Prefix** | Keep `(prefix[idx], idx)` in min-heap, pop valid roots. | $O(N \log N)$ | $O(N)$ | Extra log factor. |
| **Optimal Monotonic Deque** | Keep increasing prefix indices: pop valid front answers & pop dominated larger back prefixes. | $O(N)$ | $O(N)$ | True linear time even with negative numbers! |

### Two Key Deque Proofs
1. **Why `popleft` once `prefix[i] - prefix[dq[0]] >= k`?**
   Any future index `j > i` would give a strictly longer subarray `j - dq[0] > i - dq[0]`, so `dq[0]` can never improve the minimum length again.
2. **Why `pop` back when `prefix[dq[-1]] >= prefix[i]`?**
   If an older index `idx < i` has `prefix[idx] >= prefix[i]`, any future `j > i` satisfying `prefix[j] - prefix[idx] >= k` ALSO satisfies `prefix[j] - prefix[i] >= k` with a strictly shorter length `j - i < j - idx`.

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["Build prefix[0 .. N]"] --> B["Loop i from 0 to N"]
    B --> C{"dq not empty AND prefix[i] - prefix[dq[0]] >= k ?"}
    C -- Yes --> D["minLen = min(minLen, i - dq.popleft())"]
    D --> C
    C -- No --> E{"dq not empty AND prefix[dq[-1]] >= prefix[i] ?"}
    E -- Yes --> F["dq.pop() (dominated prefix)"]
    F --> E
    E -- No --> G["dq.append(i)"]
    G --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ since each index enters and leaves `dq` at most once.
- **Space Complexity:** $O(N)$ for prefix sums and deque.
