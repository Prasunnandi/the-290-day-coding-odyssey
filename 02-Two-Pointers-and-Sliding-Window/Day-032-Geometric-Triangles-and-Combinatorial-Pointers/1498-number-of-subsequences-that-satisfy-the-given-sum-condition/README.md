# 1498. Number of Subsequences That Satisfy the Given Sum Condition

## Problem Description
You are given an array of integers `nums` and an integer `target`.

Return *the number of **non-empty** subsequences of* `nums` *such that the sum of the minimum and maximum element on it is less or equal to* `target`. Since the answer may be too large, return it **modulo** $10^9 + 7$.

[LeetCode Problem Link](https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/)

---

## 1. Approaches Evolution: Subsequence Enumeration $\to$ Sorted Combinatorial Pointers

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Enumerate all $2^N - 1$ non-empty subsets and check `min + max <= target`. | $O(N \cdot 2^N)$ | $O(N)$ | Exponentially infeasible for $N \le 10^5$. |
| **Sort + Binary Search** | For each `left`, binary search largest `right` with `nums[left] + nums[right] <= target`. | $O(N \log N)$ | $O(N)$ | Clean but requires $N$ binary searches. |
| **Optimal Two Pointers** | Sort array, precompute `pow2[i]`, converge `left <= right` adding $2^{\text{right} - \text{left}}$. | $O(N \log N)$ | $O(N)$ | Linear post-sort pass. |

### Combinatorial Justification
1. Sorting does **not** alter the count of valid subsequences because $\min(S) + \max(S)$ depends solely on which elements are chosen, not their positions.
2. When `nums[left] + nums[right] <= target`, if we mandate that `nums[left]` is included (making it the subsequence minimum), **every** subset of the `(right - left)` elements `[left + 1 .. right]` yields a valid maximum `<= nums[right]`.
3. Counting `{nums[left]}` alone gives $2^0 = 1$ when `left == right`.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Sort nums ascending<br/>Precompute pow2[i] mod (10^9 + 7)<br/>left = 0, right = N - 1"] --> B{"left <= right ?"}
    B -- No --> C["Return total"]
    B -- Yes --> D{"nums[left] + nums[right] <= target ?"}
    D -- Yes --> E["total = (total + pow2[right - left]) % MOD<br/>left++"]
    D -- No --> F["right--"]
    E --> B
    F --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N \log N)$ sorting + $O(N)$ power precomputation and pointer scan.
- **Space Complexity:** $O(N)$ for the modular powers table `pow2`.
