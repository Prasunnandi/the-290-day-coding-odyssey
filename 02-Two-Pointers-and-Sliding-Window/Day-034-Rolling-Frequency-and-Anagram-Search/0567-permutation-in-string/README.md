# 0567. Permutation in String

## Problem Description
Given two strings `s1` and `s2`, return `true` if `s2` contains a permutation of `s1`, or `false` otherwise.

In other words, return `true` if one of `s1`'s permutations is the substring of `s2`.

[LeetCode Problem Link](https://leetcode.com/problems/permutation-in-string/)

---

## 1. Approaches Evolution: Brute Force Sort $\to$ $O(1)$-Delta Rolling Frequency

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Sort every length-`|s1|` substring of `s2` and compare to sorted `s1`. | $O(N \cdot K \log K)$ | $O(K)$ | Excessive sorting work per step. |
| **Histogram Compare** | Maintain 26-bucket frequency array; compare all 26 entries per slide. | $O(26 \cdot N)$ | $O(1)$ | Redundant 26-step check even when 24 slots didn't move. |
| **Optimal `matches` Tracker** | Maintain `matches` (count of equal slots out of 26); update on incoming/outgoing char. | $O(|s_1| + |s_2|)$ | $O(1)$ | Pure $O(1)$ per slide regardless of alphabet size. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Build s1Count[26] & initial winCount[26]<br/>matches = equal slots among 26"] --> B{"matches == 26 ?"}
    B -- Yes --> C["Return true"]
    B -- No --> D["Loop i from |s1| to |s2| - 1"]
    D --> E["Increment winCount[in], update matches"]
    E --> F["Decrement winCount[out], update matches"]
    F --> G{"matches == 26 ?"}
    G -- Yes --> C
    G -- No --> H{"More chars?"}
    H -- Yes --> D
    H -- No --> I["Return false"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(|s_1| + |s_2|)$ linear pass.
- **Space Complexity:** $O(1)$ fixed 26-element arrays.
