# 0003. Longest Substring Without Repeating Characters

## Problem Description
Given a string `s`, find the length of the **longest substring** without repeating characters.

[LeetCode Problem Link](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

---

## 1. Approaches Evolution: Brute Force $\to$ Contraction Set $\to$ Jump Map

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $O(N^2)$ substrings for duplicate characters. | $O(N^3)$ | $O(\min(N, \Sigma))$ | Fails immediately on long inputs. |
| **Sliding Set** | Shrink `left++` one char at a time until duplicate clears. | $O(2N)$ | $O(\min(N, \Sigma))$ | Visits each index up to twice. |
| **Optimal Jump Map** | Store `lastSeen[ch]`; jump `left = lastSeen[ch] + 1` whenever `lastSeen[ch] >= left`. | $O(N)$ | $O(\min(N, \Sigma))$ | Strict single pass; avoids stale backward jumps on `"abba"`. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Init lastSeen = {}, left = 0, maxLen = 0"] --> B["Loop right, ch over s"]
    B --> C{"ch in lastSeen AND lastSeen[ch] >= left ?"}
    C -- Yes --> D["Jump left = lastSeen[ch] + 1"]
    C -- No --> E["Keep current left"]
    D --> F["lastSeen[ch] = right<br/>maxLen = max(maxLen, right - left + 1)"]
    E --> F
    F --> G{"More characters?"}
    G -- Yes --> B
    G -- No --> H["Return maxLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ strictly linear single pass.
- **Space Complexity:** $O(\min(N, \Sigma))$ for the character index table ($O(1)$ for fixed ASCII `128`).
