# 0424. Longest Repeating Character Replacement

## Problem Description
You are given a string `s` and an integer `k`. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most `k` times.

Return *the length of the longest substring containing the same letter you can get after performing the above operations*.

[LeetCode Problem Link](https://leetcode.com/problems/longest-repeating-character-replacement/)

---

## 1. Approaches Evolution: $26 \times N$ Scans $\to$ Non-Shrinking `maxFreq` Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check every substring, verify `len - maxFreq <= k`. | $O(N^2)$ | $O(1)$ | Quadratic substring scan. |
| **Shrink + Rescan Max** | Shrink `left` with `while`, recomputing `max(freq)` inside window. | $O(26 \cdot N)$ | $O(1)$ | Repeated 26-letter max scans. |
| **Optimal Non-Shrinking** | Maintain monotonic `maxFreq`; only slide `left += 1` with `if` when invalid. | $O(N)$ | $O(1)$ | Window width stays monotonically valid and converges to exact `N - left`! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["freq[26] = 0, left = 0, maxFreq = 0"] --> B["Loop right from 0 to N - 1"]
    B --> C["freq[s[right]]++<br/>maxFreq = max(maxFreq, freq[s[right]])"]
    C --> D{"(right - left + 1) - maxFreq > k ?"}
    D -- Yes --> E["freq[s[left]]--<br/>left++ (maintain width)"]
    D -- No --> F["Window expands by 1!"]
    E --> G{"More chars?"}
    F --> G
    G -- Yes --> B
    G -- No --> H["Return N - left"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ strictly linear single scan.
- **Space Complexity:** $O(1)$ fixed 26-slot array.
