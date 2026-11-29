# 1572. Matrix Diagonal Sum

## Problem Description
Given a square matrix `mat`, return the sum of the matrix diagonals.

Only include the sum of all the elements on the primary diagonal and all the elements on the secondary diagonal that are not part of the primary diagonal.

[LeetCode Problem Link](https://leetcode.com/problems/matrix-diagonal-sum/)

---

## 1. Algorithmic Principle: Symmetric Diagonal Offset

In an $N \times N$ matrix:
- The **primary diagonal** elements share identical row and column indices: $(i, i)$.
- The **secondary diagonal** elements satisfy $row + col = N - 1$, meaning $col = N - 1 - i$.
- If $N$ is odd ($N \% 2 == 1$), both diagonals intersect at exactly one cell: $(N / 2, N / 2)$.
- In a single loop from $i = 0$ to $N - 1$, accumulate both $mat[i][i]$ and $mat[i][N - 1 - i]$.
- If $N$ is odd, subtract $mat[N / 2][N / 2]$ once.

---

## 2. Mermaid Trace Diagram

```mermaid
flowchart TD
    A["Start loop i from 0 to N - 1"] --> B["Add mat[i][i] and mat[i][N - 1 - i]"]
    B --> C{"i == N - 1 ?"}
    C -- No --> A
    C -- Yes --> D{"Is N odd (N % 2 != 0) ?"}
    D -- Yes --> E["Subtract mat[N/2][N/2]"]
    D -- No --> F["Return sum"]
    E --> F
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ with a single pass over $N$ rows.
- **Space Complexity:** $O(1)$ auxiliary memory.
