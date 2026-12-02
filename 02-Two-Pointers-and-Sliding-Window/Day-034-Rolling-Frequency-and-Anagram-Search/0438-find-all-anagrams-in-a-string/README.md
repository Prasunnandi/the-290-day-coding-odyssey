# 0438. Find All Anagrams in a String

## Problem Description
Given two strings `s` and `p`, return *an array of all the start indices of* `p`'s anagrams in `s`. You may return the answer in **any order**.

[LeetCode Problem Link](https://leetcode.com/problems/find-all-anagrams-in-a-string/)

---

## 1. Approaches Evolution: Brute Force $\to$ Rolling `matches` Counter

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Extract length-`k` substrings and compare sorted copies. | $O(N \cdot K \log K)$ | $O(K)$ | Repeated sorting. |
| **Optimal `matches` Window** | Maintain `pCount[26]` and `winCount[26]` + scalar `matches`; harvest `(i - k + 1)` whenever `matches == 26`. | $O(|s| + |p|)$ | $O(1)$ aux | Extends LC #567 from boolean check to full index collection. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Build initial k-window<br/>Compute matches across 26 letters"] --> B{"matches == 26 ?"}
    B -- Yes --> C["Append index 0"]
    B -- No --> D["Loop i from k to N - 1"]
    C --> D
    D --> E["Slide incoming s[i] & outgoing s[i - k]<br/>Update matches in O(1)"]
    E --> F{"matches == 26 ?"}
    F -- Yes --> G["Append (i - k + 1)"]
    F -- No --> H{"More characters?"}
    G --> H
    H -- Yes --> D
    H -- No --> I["Return indices"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(|s| + |p|)$ linear pass.
- **Space Complexity:** $O(1)$ auxiliary arrays beyond the output list.
