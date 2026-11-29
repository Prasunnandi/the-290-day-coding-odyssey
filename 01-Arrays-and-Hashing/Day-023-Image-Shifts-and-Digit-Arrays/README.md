# Day 23: Image Shifts & Digit Array Operations

## 📌 Architectural Overview & Theme
Day 23 explores 2D translation vectors and variable-precision arithmetic using fixed-width and dynamic array representations:
1. **2D Translation Vector Frequency Hashing**: Counting overlapping 1s in translated binary grids by computing pairwise coordinate difference vectors $(\Delta r, \Delta c)$ between active pixels.
2. **Positional Big-Integer Ripple Addition**: Adding an integer $k$ to a high-precision decimal digit array by folding $k$ into the place-value carry chain.
3. **In-Place Least-Significant Carry Ripple**: In-place increment of decimal arrays, short-circuiting on the first non-9 digit.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#835** | Image Overlap | Medium | $O(L_1 \cdot L_2 + N^2)$ | $O(L_1 + L_2)$ | Coordinate Difference Vector Frequency Hashing |
| **#989** | Add to Array-Form of Integer | Easy | $O(\max(N, \log_{10} K))$ | $O(1)$ aux | Place-Value Ingestion & Carry Ripple |
| **#66** | Plus One | Easy | $O(N)$ | $O(1)$ in-place | Reverse Early-Exit Carry Propagation |

---

## 💡 Algorithmic Deep-Dive

### 1. Vector Displacement Counting (LC #835)
Let $A$ and $B$ be two $N \times N$ binary grids.
- Brute-force checking all $(2N - 1) \times (2N - 1)$ shift offsets takes $O(N^4)$ operations across dense cell comparisons.
- **Sparse Feature Extraction**:
  1. Extract coordinate lists:
     $$P_A = \{ (r_a, c_a) \mid A[r_a][c_a] = 1 \}$$
     $$P_B = \{ (r_b, c_b) \mid B[r_b][c_b] = 1 \}$$
  2. For every active pair $p_a \in P_A, p_b \in P_B$, compute the displacement vector:
     $$\vec{v} = (r_a - r_b, c_a - c_b)$$
  3. Hash vector frequencies into map $M[\vec{v}]++$.
  4. The maximum frequency $\max_{\vec{v}} M[\vec{v}]$ is the maximum overlap under translation.

### 2. High-Precision Digit Array Carry Ingestion (LC #989 & #66)
When an integer $K$ is added to an array $A$ representing a number $\sum_{i=0}^{N-1} A[i] \cdot 10^{N-1-i}$:
- Treating $K$ as the carry value directly eliminates the need for separate `carry` booleans.
- At index $i$, add $A[i]$ to $K$, append $K \% 10$, and scale $K \leftarrow K // 10$.
- When $K$ still contains significant digits after exhausting $A$, the loop naturally flushes remaining high-order digits.
