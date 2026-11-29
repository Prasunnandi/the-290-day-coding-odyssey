# 0334. Increasing Triplet Subsequence

## Problem Description
Given an integer array `nums`, return `true` if there exists a triple of indices `(i, j, k)` such that `i < j < k` and `nums[i] < nums[j] < nums[k]`. If no such indices exist, return `false`.

Could you implement a solution that runs in $O(N)$ time complexity and $O(1)$ space complexity?

[LeetCode Problem Link](https://leetcode.com/problems/increasing-triplet-subsequence/)

---

## 1. Algorithmic Principle: Dual-Barrier State Invariant

Maintain two running variables initialized to $\infty$:
- `first`: The smallest value seen so far.
- `second`: The smallest value seen so far that is **strictly greater** than some prior `first`.

For each element `x`:
1. If `x <= first`: Update `first = x`.
2. Else if `x <= second`: Update `second = x`.
3. Else: `x > second`. We have found a value larger than `second`. Because `second` was only established after some prior element was smaller than it, an increasing triplet sequence of length 3 is mathematically guaranteed. Return `true`.

### Common Beginner Question
*What if `first` is updated to a smaller value AFTER `second` was set, appearing at an index after `second`?*
- The previous value of `first` was at an index **before** `second`.
- Even if `first` is replaced by a newer, smaller number, `second` still represents a valid second element in an increasing pair that occurred before the current `x`. Thus, any `x > second` is valid!

---

## 2. Mermaid State Transition Diagram

```mermaid
stateDiagram-v2
    [*] --> Init: first=INF, second=INF
    Init --> UpdateFirst: x <= first
    UpdateFirst --> UpdateFirst: x <= first
    UpdateFirst --> UpdateSecond: first < x <= second
    UpdateSecond --> UpdateFirst: x <= first (lowers baseline)
    UpdateSecond --> UpdateSecond: first < x <= second
    UpdateSecond --> FoundTriplet: x > second
    FoundTriplet --> [*]: Return TRUE
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single pass over array.
- **Space Complexity:** $O(1)$ auxiliary variables.
