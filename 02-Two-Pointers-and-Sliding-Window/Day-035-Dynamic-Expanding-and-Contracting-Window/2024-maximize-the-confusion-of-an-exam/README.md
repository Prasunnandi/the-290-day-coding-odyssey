# 2024. Maximize the Confusion of an Exam

## Problem Description
A teacher is writing a test with `n` true/false questions, with `'T'` denoting true and `'F'` denoting false. You are given a string `answerKey` and an integer `k`, the maximum number of times you may flip an answer (`'T'` to `'F'` or `'F'` to `'T'`).

Return *the maximum number of consecutive `'T'`s or `'F'`s in the answer key after performing the operation at most `k` times*.

[LeetCode Problem Link](https://leetcode.com/problems/maximize-the-confusion-of-an-exam/)

---

## 1. Approaches Evolution: Two Separate Passes $\to$ Single Unified Binary Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all substrings for `min(T, F) <= k`. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Two-Pass Window** | Run sliding window once flipping `'F'->'T'`, once flipping `'T'->'F'`. | $O(2N)$ | $O(1)$ | Visits every character twice. |
| **Optimal Unified Window** | Track both `countT` and `countF`; valid iff `min(countT, countF) <= k`. | $O(N)$ | $O(1)$ | Single linear pass; non-shrinking width yields `N - left`. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["countT = 0, countF = 0, left = 0"] --> B["Loop right over answerKey"]
    B --> C["Increment countT or countF"]
    C --> D{"min(countT, countF) > k ?"}
    D -- Yes --> E["Decrement count for answerKey[left]<br/>left++"]
    D -- No --> F["Window width expands"]
    E --> G{"More chars?"}
    F --> G
    G -- Yes --> B
    G -- No --> H["Return N - left"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ strictly linear single pass.
- **Space Complexity:** $O(1)$ scalar counters only.
