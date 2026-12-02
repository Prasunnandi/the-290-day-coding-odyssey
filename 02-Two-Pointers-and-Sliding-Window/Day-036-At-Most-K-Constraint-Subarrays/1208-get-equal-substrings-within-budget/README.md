# 1208. Get Equal Substrings Within Budget

## Problem Description
You are given two strings `s` and `t` of the same length and an integer `maxCost`.

Changing the $i^{\text{th}}$ character of `s` to $i^{\text{th}}$ character of `t` costs `|s[i] - t[i]|` (the absolute difference between the ASCII values of the characters).

Return *the maximum length of a substring of* `s` *that can be changed to be the same as the corresponding substring of* `t` *with a cost less than or equal to* `maxCost`.

[LeetCode Problem Link](https://leetcode.com/problems/get-equal-substrings-within-budget/)

---

## 1. Approaches Evolution: Prefix Costs + Binary Search $\to$ $O(1)$-Space Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all substrings `[i .. j]` summing absolute diffs. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Prefix Cost + Binary Search** | Precompute `pref[N]`, binary search earliest valid start per index. | $O(N \log N)$ | $O(N)$ | Extra cost array & log search factor. |
| **Optimal Sliding Window** | Accumulate `currCost += |s[r]-t[r]|`; shrink `left` while `currCost > maxCost`. | $O(N)$ | $O(1)$ | Computes ASCII diffs lazily on the fly with zero array overhead. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["left = 0, currCost = 0, maxLen = 0"] --> B["Loop right from 0 to N - 1"]
    B --> C["currCost += abs(s[right] - t[right])"]
    C --> D{"currCost > maxCost ?"}
    D -- Yes --> E["currCost -= abs(s[left] - t[left])<br/>left++"]
    E --> D
    D -- No --> F["maxLen = max(maxLen, right - left + 1)"]
    F --> G{"More chars?"}
    G -- Yes --> B
    G -- No --> H["Return maxLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear pass over `s` and `t`.
- **Space Complexity:** $O(1)$ constant auxiliary registers.
