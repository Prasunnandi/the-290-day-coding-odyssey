# 2516. Take K of Each Character From Left and Right

## Problem Description
You are given a string `s` consisting of the characters `'a'`, `'b'`, and `'c'` and a non-negative integer `k`. Each minute, you may take either the **leftmost** character of `s`, or the **rightmost** character of `s`.

Return *the **minimum** number of minutes needed for you to take **at least*** `k` *of each character, or return* `-1` *if it is not possible*.

[LeetCode Problem Link](https://leetcode.com/problems/take-k-of-each-character-from-left-and-right/)

---

## 1. Approaches Evolution: Prefix Binary Search $\to$ Complement Middle Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Explore prefix/suffix cuts across all combinations. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Prefix + Binary Search** | Precompute prefix counts; for each prefix length binary search smallest suffix. | $O(N \log N)$ | $O(N)$ | Extra prefix matrix & log factor. |
| **Optimal Complement Window** | Maximize skipped middle window keeping `window[c] <= total[c] - k` for each char. | $O(N)$ | $O(1)$ | Pure linear two-pointer scan with 3-slot frequency counter. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Count total['a','b','c']"] --> B{"min(total) < k ?"}
    B -- Yes --> C["Return -1"]
    B -- No --> D["limit[c] = total[c] - k<br/>left = 0, maxMid = 0"]
    D --> E["Expand right: window[c]++"]
    E --> F{"window[c] > limit[c] ?"}
    F -- Yes --> G["window[s[left]]--, left++"]
    G --> F
    F -- No --> H["maxMid = max(maxMid, right - left + 1)"]
    H --> I{"More chars?"}
    I -- Yes --> E
    I -- No --> J["Return N - maxMid"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear two-pointer scan.
- **Space Complexity:** $O(1)$ fixed 3-element integer arrays.
