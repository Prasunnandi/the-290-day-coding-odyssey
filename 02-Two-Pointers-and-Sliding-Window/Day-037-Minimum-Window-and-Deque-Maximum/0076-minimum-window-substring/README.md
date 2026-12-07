# 0076. Minimum Window Substring

## Problem Description
Given two strings `s` and `t` of lengths `m` and `n` respectively, return *the **minimum window substring** of* `s` *such that every character in* `t` *(**including duplicates**) is included in the window*. If there is no such substring, return *the empty string* `""`.

[LeetCode Problem Link](https://leetcode.com/problems/minimum-window-substring/)

---

## 1. Approaches Evolution: Brute Force $\to$ Contract-to-Minimal Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ substrings validating frequency containment of `t`. | $O(N^2 \cdot \Sigma)$ | $O(\Sigma)$ | TLE on large inputs. |
| **Filtered Indices Window** | Filter `s` to only characters present in `t`, then slide window. | $O(|s| + |t|)$ | $O(|s|)$ | Helpful only when `s` is mostly irrelevant noise. |
| **Optimal Dual-Tracker** | Expand `right` until `formed == required`; greedily shrink `left` updating best span. | $O(|s| + |t|)$ | $O(\Sigma)$ | Pure linear two-pointer scan; stores only `(bestLen, bestLeft)` until final slice. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Build need[t], required = unique(t)<br/>formed = 0, left = 0"] --> B["Expand right: window[s[right]]++"]
    B --> C{"window[c] == need[c] ?"}
    C -- Yes --> D["formed++"]
    C -- No --> E{"formed == required ?"}
    D --> E
    E -- Yes --> F["Update bestLen, bestLeft<br/>window[s[left]]--, decrement formed if < need<br/>left++"]
    F --> E
    E -- No --> G{"More chars?"}
    G -- Yes --> B
    G -- No --> H["Return best substring or empty"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(|s| + |t|)$ since both `left` and `right` traverse `s` at most once.
- **Space Complexity:** $O(\Sigma)$ for fixed 128-entry ASCII arrays.
