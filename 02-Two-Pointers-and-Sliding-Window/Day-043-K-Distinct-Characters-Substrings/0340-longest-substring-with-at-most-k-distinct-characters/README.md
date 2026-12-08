# 0340. Longest Substring with At Most K Distinct Characters

## Problem Description
Given a string `s` and an integer `k`, return *the length of the longest substring of* `s` *that contains at most* `k` *distinct characters*.

[LeetCode Problem Link](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/)

---

## 1. Approaches Evolution: Brute Force $\to$ Dynamic Frequency Map Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check every substring counting unique characters via Set. | $O(N^2)$ | $O(k)$ | Quadratic TLE. |
| **Optimal Sliding Window** | Track active window frequencies; evict from `left` while `len(freq) > k`. | $O(N)$ | $O(k)$ | Handles `k == 0` and arbitrary characters cleanly. |

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized across both pointers.
- **Space Complexity:** $O(k)$ storing at most `k + 1` keys simultaneously.
