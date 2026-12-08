# 0395. Longest Substring with At Least K Repeating Characters

## Problem Description
Given a string `s` and an integer `k`, return *the length of the longest substring of* `s` *such that the frequency of each character in this substring is greater than or equal to* `k`.

[LeetCode Problem Link](https://leetcode.com/problems/longest-substring-with-at-least-k-repeating-characters/)

---

## 1. Approaches Evolution: Divide & Conquer $\to$ Parameterized Unique-Bound Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ substrings validating min frequency `>= k`. | $O(N^2)$ | $O(1)$ | Quadratic TLE. |
| **Divide & Conquer** | Split string on characters occurring `< k` times globally, recurse. | $O(26 \cdot N)$ | $O(26)$ stack | Clean recursion stack depth at most 26. |
| **Optimal Fixed-Unique Window** | Loop `targetUnique` from `1` to `maxUnique`; run monotonic sliding window contracting when `uniqueInWin > targetUnique`. | $O(26 \cdot N)$ | $O(1)$ | Iterative strictly $O(1)$ space; turns non-monotonic `>= k` into monotonic exact-unique windows! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Loop targetUnique from 1 to maxUnique"] --> B["Expand right: increment counts, uniqueInWin, atLeastK"]
    B --> C{"uniqueInWin > targetUnique ?"}
    C -- Yes --> D["Contract left: update counts, uniqueInWin, atLeastK"]
    D --> C
    C -- No --> E{"uniqueInWin == targetUnique AND uniqueInWin == atLeastK ?"}
    E -- Yes --> F["bestLen = max(bestLen, right - left + 1)"]
    E -- No --> G["Next character"]
    F --> G
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(26 \cdot N) = O(N)$ linear passes over `s`.
- **Space Complexity:** $O(1)$ fixed 26-slot array.
