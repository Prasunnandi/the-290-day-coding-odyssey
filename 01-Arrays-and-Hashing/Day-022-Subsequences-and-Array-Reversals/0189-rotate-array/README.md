# 0189. Rotate Array

## Problem Description
Given an integer array `nums`, rotate the array to the right by `k` steps, where `k` is non-negative.

Could you do it in-place with $O(1)$ extra space?

[LeetCode Problem Link](https://leetcode.com/problems/rotate-array/)

---

## 1. Algorithmic Principle: Symmetry Reversal Theorem

Let array `nums` have length $N$, and normalize $k = k \% N$.
- Rotating right by $k$ moves the suffix of length $k$ to the front, and the prefix of length $N - k$ to the back.
- If we denote prefix as $A$ and suffix as $B$:
  $$\text{Original} = [A, B]$$
  $$\text{Target} = [B, A]$$
- Reverse entire array:
  $$\text{Reverse}([A, B]) = [B^R, A^R]$$
- Reverse first $k$ elements:
  $$\text{Reverse}(B^R) = (B^R)^R = B$$
- Reverse remaining $N - k$ elements:
  $$\text{Reverse}(A^R) = (A^R)^R = A$$
- Result: $[B, A]$, achieved with exactly 3 linear sub-array reversals.

---

## 2. Mermaid Transformation Trace

```mermaid
flowchart TD
    A["Original: [1, 2, 3, 4 | 5, 6, 7] (k=3)"] --> B["Step 1: Reverse All<br/>[7, 6, 5 | 4, 3, 2, 1]"]
    B --> C["Step 2: Reverse first k=3<br/>[5, 6, 7 | 4, 3, 2, 1]"]
    C --> D["Step 3: Reverse remaining n-k=4<br/>[5, 6, 7 | 1, 2, 3, 4]"]
    D --> E["Target Achieved in O(N) Time, O(1) Space"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because every element is swapped at most twice across the 3 reversals.
- **Space Complexity:** $O(1)$ strictly in-place.
