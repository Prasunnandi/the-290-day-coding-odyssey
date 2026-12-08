# 1234. Replace the Substring for Balanced String

## Problem Description
You are given a string `s` of length `n` containing only four kinds of characters: `'Q'`, `'W'`, `'E'`, and `'R'`.
A string is **balanced** if each of its characters appears `n / 4` times.
Return *the minimum length of the substring that can be replaced with any other string of the same length to make `s` balanced*.

[LeetCode Problem Link](https://leetcode.com/problems/replace-the-substring-for-balanced-string/)

---

## 1. Approaches Evolution: Substring Search $\to$ Outer-Frequency Ceiling Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ substrings validating outside frequencies `<= n/4`. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Binary Search + Prefix** | Fix `left`, binary search shortest `right`. | $O(N \log N)$ | $O(N)$ | Extra prefix table. |
| **Optimal Sliding Window** | Track counts **outside** `[left .. right]`; contract `left` while all 4 outer counts `<= n/4`. | $O(N)$ | $O(1)$ | Replacing any substring is feasible iff no outside char exceeds quota. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Compute global outside counts"] --> B{"All 4 counts <= n / 4 ?"}
    B -- Yes --> C["Return 0"]
    B -- No --> D["Expand right: outside[s[right]]--"]
    D --> E{"All 4 outside counts <= n / 4 ?"}
    E -- Yes --> F["minLen = min(minLen, right - left + 1)<br/>outside[s[left]]++, left++"]
    F --> E
    E -- No --> G{"More chars?"}
    G -- Yes --> D
    G -- No --> H["Return minLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single two-pointer pass.
- **Space Complexity:** $O(1)$ fixed 4-letter counters.
