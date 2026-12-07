# 1248. Count Number of Nice Subarrays

## Problem Description
Given an array of integers `nums` and an integer `k`. A continuous subarray is called **nice** if there are `k` odd numbers on it.

Return *the number of **nice** sub-arrays*.

[LeetCode Problem Link](https://leetcode.com/problems/count-number-of-nice-subarrays/)

---

## 1. Approaches Evolution: Prefix Parity Hash Map ($O(N)$ Space) $\to$ `AtMost` Difference ($O(1)$ Space)

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Count odds inside every `[i .. j]` slice. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Prefix Sum Map** | Store `oddPrefixCount[prefix]` in hash map; add `map[curr - k]`. | $O(N)$ | $O(N)$ | Extra hash allocations. |
| **Optimal `AtMost` Trick** | Treat `num & 1` as binary indicator; return `atMostOdds(k) - atMostOdds(k - 1)`. | $O(N)$ | $O(1)$ | Strictly $O(1)$ memory! |

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ across two sliding-window passes.
- **Space Complexity:** $O(1)$ scalar variables only.
