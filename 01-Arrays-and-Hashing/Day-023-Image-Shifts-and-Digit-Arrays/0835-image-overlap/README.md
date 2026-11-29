# 0835. Image Overlap

## Problem Description
You are given two images, `img1` and `img2`, represented as binary, square matrices of size `n x n`. A translation of one image consists of choosing any number of pixels to move it (left, right, up, or down) by any number of units.

Return the largest possible overlap (the count of matching `1`s that share the same position) after translating one image.

[LeetCode Problem Link](https://leetcode.com/problems/image-overlap/)

---

## 1. Algorithmic Principle: Relative Vector Displacement Hashing

- In an $N \times N$ grid, any translation corresponds to a discrete 2D displacement vector $\vec{v} = (\Delta r, \Delta c)$.
- If a pixel in `img1` at $(r_1, c_1)$ and a pixel in `img2` at $(r_2, c_2)$ both equal 1, they will overlap if and only if `img1` is shifted by:
  $$\Delta r = r_1 - r_2, \quad \Delta c = c_1 - c_2$$
- Each pair of active pixels $((r_1, c_1), (r_2, c_2))$ votes for exactly one translation vector $\vec{v}$.
- The vector $\vec{v}$ receiving the most votes represents the optimal alignment.
- Thus, extracting all active 1-coordinates and counting vector differences in a hash map solves the problem in $O(L_1 \cdot L_2 + N^2)$ time.

---

## 2. Mermaid Workflow

```mermaid
flowchart TD
    A["Scan img1 & img2: Extract coordinates of all 1s"] --> B["ones1 = [(r1, c1)...], ones2 = [(r2, c2)...]"]
    B --> C["For each p1 in ones1 and p2 in ones2:"]
    C --> D["vec = (p1.r - p2.r, p1.c - p2.c)"]
    D --> E["hash_map[vec]++"]
    E --> F["Track maximum count in hash_map"]
    F --> G["Return max_overlap"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(L_1 \cdot L_2 + N^2)$ where $L_1, L_2 \le N^2$ are the number of 1s. In the worst case of solid 1s, $O(N^4)$, but drastically faster on sparse matrices.
- **Space Complexity:** $O(L_1 + L_2)$ to store point lists and difference hashes.
