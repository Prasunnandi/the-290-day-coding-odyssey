# 0792. Number of Matching Subsequences

## Problem Description
Given a string `s` and an array of strings `words`, return *the number of* `words[i]` *that is a subsequence of* `s`.

[LeetCode Problem Link](https://leetcode.com/problems/number-of-matching-subsequences/)

---

## 1. Approaches Evolution: Per-Word Rescan $\to$ Next-Letter Waiting Buckets

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force Two-Pointer** | Scan all of `s` independently for every word in `words`. | $O(|W| \cdot |s|)$ | $O(1)$ | Up to $5000 \times 50000 = 2.5 \times 10^8$ scans. |
| **Binary Search Indices** | Store sorted occurrence indices per char in `s`; binary search next valid index. | $O(|s| + \sum |w| \log |s|)$ | $O(|s|)$ | Logarithmic factor per letter. |
| **Optimal Waiting Buckets** | Bucket word pointers by their current target character; scan `s` once advancing matching buckets. | $O(|s| + \sum |w|)$ | $O(|W|)$ | True single scan over `s`; zero binary searches! |

---

## 2. Mermaid State Advancement

```mermaid
flowchart TD
    A["Bucket each word pointer at buckets[word[0]]"] --> B["Loop ch over s"]
    B --> C["Take waiting list = buckets[ch]<br/>Reset buckets[ch] = []"]
    C --> D["For each word pointer in waiting:<br/>Advance char index by 1"]
    D --> E{"Word exhausted?"}
    E -- Yes --> F["matchedCount++"]
    E -- No --> G["Re-bucket into buckets[nextChar]"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(|s| + \sum |w|)$ since every character in every word advances at most once.
- **Space Complexity:** $O(|words|)$ storing one pointer per active word.
