# 0680. Valid Palindrome II

## Problem Description
Given a string `s`, return `true` *if the `s` can be palindrome after deleting **at most one** character from it*.

[LeetCode Problem Link](https://leetcode.com/problems/valid-palindrome-ii/)

---

## 1. Approaches Evolution: Deletion Brute Force $\to$ Convergent Branching

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Remove each index `i` in `0 .. N - 1`, check if remainder is a palindrome. | $O(N^2)$ | $O(N)$ | Redundant substring checks. |
| **Optimal Branch Scan** | Converge `left` & `right`; on first mismatch check `(left + 1, right)` OR `(left, right - 1)`. | $O(N)$ | $O(1)$ | Deletion budget of 1 only ever splits at the first mismatch. |

### Why Only Check the First Mismatch?
Outer matched characters `s[0 .. left - 1]` and `s[right + 1 .. N - 1]` already satisfy exact symmetry. At the first mismatch `s[left] != s[right]`, a valid palindrome **must** delete either `s[left]` or `s[right]`; keeping both makes symmetry impossible regardless of interior characters. Thus testing `[left + 1 .. right]` and `[left .. right - 1]` with zero remaining deletions is both necessary and sufficient.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["left = 0, right = N - 1"] --> B{"left < right ?"}
    B -- No --> C["Return true"]
    B -- Yes --> D{"s[left] == s[right] ?"}
    D -- Yes --> E["left++, right--"]
    E --> B
    D -- No --> F["Check isPal(left + 1, right) OR isPal(left, right - 1)"]
    F -- True --> C
    F -- False --> G["Return false"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because the outer scan plus at most two inner $O(N)$ palindrome checks execute in linear time.
- **Space Complexity:** $O(1)$ auxiliary pointers; no substring slicing allocations required.
