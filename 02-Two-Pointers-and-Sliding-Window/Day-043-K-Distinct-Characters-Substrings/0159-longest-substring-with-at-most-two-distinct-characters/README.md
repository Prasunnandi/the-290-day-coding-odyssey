# 0159. Longest Substring with At Most Two Distinct Characters

## Problem Description
Given a string `s`, return *the length of the longest substring that contains at most **two distinct characters***.

[LeetCode Problem Link](https://leetcode.com/problems/longest-substring-with-at-most-two-distinct-characters/)

---

## 1. Approaches Evolution: Contraction Loop $\to$ Last-Seen Jump Pointer

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ substrings. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Frequency Contraction** | Shrink `left++` slowly until 1 character drops to 0. | $O(2N)$ | $O(1)$ | Multiple loop iterations on eviction. |
| **Optimal Jump Map** | Store `lastSeen[ch]`; when 3rd distinct key appears, jump `left = min(lastSeen.values()) + 1`. | $O(N)$ | $O(1)$ | Finding min over 3 entries is $O(1)$, yielding strict single-pass streaming! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["lastSeen = {}, left = 0, maxLen = 0"] --> B["Loop right, ch over s"]
    B --> C["lastSeen[ch] = right"]
    C --> D{"len(lastSeen) > 2 ?"}
    D -- Yes --> E["evictIdx = min(lastSeen.values())<br/>Delete s[evictIdx], jump left = evictIdx + 1"]
    D -- No --> F["Keep left"]
    E --> G["maxLen = max(maxLen, right - left + 1)"]
    F --> G
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ true single pass.
- **Space Complexity:** $O(1)$ dictionary contains at most 3 keys.
