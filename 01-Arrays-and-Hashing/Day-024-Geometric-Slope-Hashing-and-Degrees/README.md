# Day 24: Geometric Slope Hashing & Degree Counts

## 📌 Architectural Overview & Theme
Day 24 bridges computational geometry and discrete graph degree invariants using robust hash-map mappings:
1. **Net Degree Invariant in Directed Relationships**: Identifying a sink node in a directed graph using single-array net degree balance ($\text{in-degree} - \text{out-degree} = N - 1$).
2. **Exact Rational Slope Hashing with GCD Canonicalization**: Grouping collinear points without floating-point precision loss by reducing coordinate differentials $(\Delta x, \Delta y)$ via Euclidean greatest common divisor.
3. **Axis-Aligned Reflection Invariant Hashing**: Verifying bilateral vertical symmetry across a 2D point cloud in $O(N)$ time by validating point existence against the bounding reflection axis $x = (x_{\min} + x_{\max}) / 2$.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#997** | Find the Town Judge | Easy | $O(N + E)$ | $O(N)$ | Net Degree Balance Tabulation |
| **#149** | Max Points on a Line | Hard | $O(N^2)$ | $O(N)$ | Coprime Rational Slope Vector Hashing |
| **#356** | Line Reflection | Medium | $O(N)$ | $O(N)$ | Dual-Coordinate Reflection Set Invariant |

---

## 💡 Algorithmic Deep-Dive

### 1. Rational Slope Coprime Canonicalization (LC #149)
Comparing slopes using floating-point division $\frac{\Delta y}{\Delta x}$ introduces IEEE 754 precision inaccuracies and hashing collisions.
Instead, represent every slope as a canonical coprime fraction:
1. Compute $\Delta x = x_j - x_i$ and $\Delta y = y_j - y_i$.
2. Compute greatest common divisor: $g = \gcd(|\Delta x|, |\Delta y|)$.
3. Reduce: $\Delta x \leftarrow \Delta x / g$, $\Delta y \leftarrow \Delta y / g$.
4. **Canonical Sign Normalization**:
   - If $\Delta x < 0$ or ($\Delta x == 0$ and $\Delta y < 0$): negate both components:
     $$\Delta x \leftarrow -\Delta x, \quad \Delta y \leftarrow -\Delta y$$
5. Hash the tuple $(\Delta x, \Delta y)$ directly into an integer-keyed map.

### 2. Line Reflection Symmetry Invariant (LC #356)
If a vertical reflection line $x = c$ exists for a point cloud:
- The extreme boundaries $x_{\min}$ and $x_{\max}$ must reflect onto each other:
  $$c = \frac{x_{\min} + x_{\max}}{2}$$
- The sum of any point's $x$-coordinate and its reflection's $x$-coordinate must equal a constant:
  $$S = x + x' = x_{\min} + x_{\max} \implies x' = S - x$$
- Store all unique $(x, y)$ in a hash set. For each $(x, y)$, assert $(S - x, y)$ exists in the set.
