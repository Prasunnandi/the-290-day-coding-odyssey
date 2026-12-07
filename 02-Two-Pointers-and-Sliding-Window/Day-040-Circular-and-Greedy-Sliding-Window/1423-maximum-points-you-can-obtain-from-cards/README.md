# 1423. Maximum Points You Can Obtain from Cards

## Problem Description
There are several cards **arranged in a row**, and each card has an associated number of points given in the integer array `cardPoints`.

In one step, you can take one card from the beginning or from the end of the row. You have to take exactly `k` cards.

Return *the maximum score you can obtain*.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/)

---

## 1. Approaches Evolution: DP Recursion $\to$ Prefix-Suffix Arrays $\to$ Interior Min-Sum Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Recursion / DP** | Explore picking left vs right recursively `(l, r, rem)`. | $O(2^k)$ | $O(k)$ | Exponential TLE. |
| **Prefix + Suffix Arrays** | Precompute left `k` prefix sums and right `k` suffix sums, test splits. | $O(k)$ | $O(k)$ | Allocates auxiliary arrays. |
| **Optimal Complement Window** | Find contiguous middle block of fixed width `n - k` with minimum sum; return `totalSum - minMidSum`. | $O(N)$ | $O(1)$ | Fixed-width rolling window with zero extra arrays! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["total = sum(cardPoints)<br/>midLen = N - k"] --> B{"midLen == 0 ?"}
    B -- Yes --> C["Return total"]
    B -- No --> D["Compute initial windowSum of size midLen<br/>minWindow = windowSum"]
    D --> E["Slide fixed window across rest of array"]
    E --> F["windowSum += cardPoints[i] - cardPoints[i - midLen]<br/>minWindow = min(minWindow, windowSum)"]
    F --> G{"More cards?"}
    G -- Yes --> E
    G -- No --> H["Return total - minWindow"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear single scan over the array.
- **Space Complexity:** $O(1)$ strictly constant memory.
