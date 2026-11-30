# Day 28: Area Optimization & Trapping Rain Water

## 📌 Architectural Overview & Theme
Geometric volume calculations and text editor simulations present classic scenarios where brute-force nested iterations can be collapsed into strictly linear $O(N)$ passes with $O(1)$ auxiliary memory:
1. **Greedy Bottleneck Elimination in 2D Geometry**: Maximizing rectangular bounding area $(R - L) \times \min(h_L, h_R)$ by always moving the limiting shorter wall inward.
2. **Dual-Elevation Peak Boundary Convergence**: Trapping rain water over irregular elevation profiles in $O(N)$ time and strictly $O(1)$ space by maintaining running peak barriers from both edges.
3. **Reverse Two-Pointer Text Buffer Simulation**: Comparing editor strings with destructive backspace characters in $O(1)$ memory by parsing backwards from the final terminal states.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#11** | Container With Most Water | Medium | $O(N)$ | $O(1)$ | Greedy Bottleneck Elimination |
| **#42** | Trapping Rain Water | Hard | $O(N)$ | $O(1)$ | Dual-Elevation Peak Boundary Convergence |
| **#844** | Backspace String Compare | Easy | $O(N + M)$ | $O(1)$ | Reverse Two-Pointer Active Character Scan |

---

## 💡 Algorithmic Deep-Dive

### 1. The Bottleneck Invariant (LC #11)
Given indices $L$ and $R$ with $L < R$:
$$\text{Area}(L, R) = (R - L) \times \min(h[L], h[R])$$
Suppose $h[L] < h[R]$.
- Any other right boundary $R' < R$ will have width $R' - L < R - L$.
- The height of container $(L, R')$ is $\min(h[L], h[R']) \le h[L]$.
- Therefore:
  $$\text{Area}(L, R') = (R' - L) \times \min(h[L], h[R']) < (R - L) \times h[L] = \text{Area}(L, R)$$
- Thus, holding $L$ fixed while shifting $R$ can NEVER produce a larger area than $(L, R)$.
- The only candidate that can potentially exceed the current area must abandon $L$.
- Hence, moving $L \leftarrow L + 1$ is mathematically optimal and eliminates all $(L, R')$ in $O(1)$.

### 2. Trapping Rain Water Invariant (LC #42)
Water trapped at index $i$ depends on the lower of two flanking maximums:
$$\text{Water}[i] = \max(0, \min(\text{max\_left}[i], \text{max\_right}[i]) - h[i])$$
Using dual pointers $L = 0, R = N - 1$ with running peaks `left_max` and `right_max`:
- If $h[L] < h[R]$:
  - We know that `left_max` is strictly bounded by $h[R]$, which guarantees that some barrier to the right is at least as high as `left_max`.
  - Therefore, water at $L$ is solely determined by `left_max`:
    $$\text{water} += \max(0, \text{left\_max} - h[L])$$
  - Advance $L \leftarrow L + 1$.
- Symmetrically, if $h[R] \le h[L]$:
  - Water at $R$ is solely determined by `right_max`:
    $$\text{water} += \max(0, \text{right\_max} - h[R])$$
  - Retreat $R \leftarrow R - 1$.
- Eliminates prefix/suffix arrays and monotonic stacks entirely, achieving $O(N)$ time and $O(1)$ memory!
