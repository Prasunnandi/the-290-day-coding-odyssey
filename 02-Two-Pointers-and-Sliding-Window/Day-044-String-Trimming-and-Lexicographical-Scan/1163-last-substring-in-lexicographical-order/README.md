# 1163. Last Substring in Lexicographical Order

## Problem Description
Given a string `s`, return *the last substring of* `s` *in lexicographical order*.

[LeetCode Problem Link](https://leetcode.com/problems/last-substring-in-lexicographical-order/)

---

## 1. Approaches Evolution: Suffix Sort ($O(N^2 \log N)$) $\to$ Two-Pointer Dominance ($O(N)$)

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Extract all substrings or suffixes and sort lexicographically. | $O(N^2)$ | $O(N^2)$ | Exceeds time & memory on $N = 4 \times 10^5$. |
| **Suffix Array** | Build full suffix array + LCP table. | $O(N \log N)$ | $O(N)$ | Complex implementation; extra $O(N)$ memory. |
| **Optimal Duval Two Pointers** | Pit best suffix `i` against challenger `j` across matched offset `k`; eliminate dominated ranges in batch jumps. | $O(N)$ | $O(1)$ | Whenever `s[i+k] < s[j+k]`, every `i+t` (`0 <= t <= k`) is strictly beaten by `j+t`, so `i` jumps to `max(i+k+1, j)`! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["i = 0, j = 1, k = 0"] --> B{"j + k < N ?"}
    B -- No --> C["Return s[i :]"]
    B -- Yes --> D{"Compare s[i + k] vs s[j + k]"}
    D -- "Equal" --> E["k++"]
    D -- "s[i+k] < s[j+k]" --> F["i = max(i + k + 1, j)<br/>j = i + 1, k = 0"]
    D -- "s[i+k] > s[j+k]" --> G["j = j + k + 1, k = 0"]
    E --> B
    F --> B
    G --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because `(i + j + k)` strictly increases on every step until `j + k >= N`.
- **Space Complexity:** $O(1)$ strictly in-place scalar indices.
