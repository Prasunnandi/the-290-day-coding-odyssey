# 1456. Maximum Number of Vowels in a Substring of Given Length

## Problem Description
Given a string `s` and an integer `k`, return *the maximum number of vowel letters in any substring of* `s` *with length* `k`.

Vowel letters in English are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/)

---

## 1. Approaches Evolution: Substring Count $\to$ Rolling Characteristic Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Extract all substrings of length `k` and recount vowels inside each. | $O(N \cdot k)$ | $O(k)$ | Fails on $N = 10^5, k = 5 \times 10^4$. |
| **Optimal Fixed Window** | Treat vowel membership as $0/1$ indicator; add entering char and subtract leaving char. | $O(N)$ | $O(1)$ | Early-exits when `maxVowels == k`. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Count vowels in s[0 .. k - 1]<br/>maxVowels = currVowels"] --> B{"maxVowels == k ?"}
    B -- Yes --> C["Early Return k"]
    B -- No --> D["Loop i from k to N - 1"]
    D --> E["currVowels += isVowel(s[i]) - isVowel(s[i - k])"]
    E --> F["maxVowels = max(maxVowels, currVowels)"]
    F --> G{"maxVowels == k ?"}
    G -- Yes --> C
    G -- No --> H{"More chars?"}
    H -- Yes --> D
    H -- No --> I["Return maxVowels"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single scan; often terminates early when a window saturates with $k$ vowels.
- **Space Complexity:** $O(1)$ fixed vowel set and counters.
