# 1577. Number of Ways Where Square Equals Product of Two Numbers

## Problem Description
Given two arrays of integers `nums1` and `nums2`, return the number of triplets formed (type 1 and type 2) under the following rules:
- **Type 1:** Triplet `(i, j, k)` if `nums1[i]^2 == nums2[j] * nums2[k]` where `0 <= i < nums1.length` and `0 <= j < k < nums2.length`.
- **Type 2:** Triplet `(i, j, k)` if `nums2[i]^2 == nums1[j] * nums1[k]` where `0 <= i < nums2.length` and `0 <= j < k < nums1.length`.

[LeetCode Problem Link](https://leetcode.com/problems/number-of-ways-where-square-equals-product-of-two-numbers/)

---

## 1. Approaches Evolution: Brute Force $\to$ Compressed Product Pointers

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Check all $N \cdot M^2 + M \cdot N^2$ index triples. | $O(N \cdot M^2 + M \cdot N^2)$ | $O(1)$ | Up to $10^9$ operations; TLE. |
| **Hash Map Two-Product** | For each unique `x`, scan factor array tracking `seen[target / val]` divisibility. | $O(U_1 \cdot M + U_2 \cdot N)$ | $O(N + M)$ | Clean; needs modulo divisibility check. |
| **Compressed Two Pointers** | Compress factors to sorted `(val, freq)` pairs; run converging `left <= right` on product. | $O(U_1 U_2 + N \log N + M \log M)$ | $O(N + M)$ | Skips duplicates identically in batches; zero division checks; **uses 64-bit `long`** for $10^{10}$ products. |

### Crucial Overflow Guard (Java)
Since elements can reach $10^5$, computing `nums[i] * nums[i]` or `factors[l] * factors[r]` can yield $10^{10} > 2^{31} - 1$. Casting values to 64-bit `long` prior to multiplication is mandatory.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Compress squares to frequency map<br/>Compress factors to sorted (val, freq) list"] --> B["For each unique square root (x, cx):<br/>target = x * x"]
    B --> C["Initialize left = 0, right = U - 1"]
    C --> D{"left <= right ?"}
    D -- No --> E["Next unique x"]
    D -- Yes --> F["prod = val[left] * val[right]"]
    F --> G{"Compare prod vs target"}
    G -- "prod < target" --> H["left++"]
    G -- "prod > target" --> I["right--"]
    G -- "prod == target" --> J{"left == right ?"}
    J -- Yes --> K["ways += cx * freq[left]*(freq[left]-1)/2<br/>break"]
    J -- No --> L["ways += cx * freq[left] * freq[right]<br/>left++, right--"]
    H --> D
    I --> D
    L --> D
    K --> E
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(U_1 \cdot U_2 + N \log N + M \log M)$ where $U_1, U_2 \le 1000$ are unique value counts.
- **Space Complexity:** $O(N + M)$ for compressed maps/arrays.
