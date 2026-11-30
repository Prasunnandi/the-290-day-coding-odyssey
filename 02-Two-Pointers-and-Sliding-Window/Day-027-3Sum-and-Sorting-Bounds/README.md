# Day 27: 3Sum & Sorting Bounds

## 📌 Architectural Overview & Theme
Tri-element relationships ($i < j < k$) form the theoretical bridge between linear scans and quadratic two-pointer optimization.
By sorting the input sequence, we gain directional monotonicity that allows us to either locate exact sums or count entire intervals of valid combinations simultaneously:
1. **Sorted 3Sum Deduplication Invariants**: Finding all unique triplets that sum to 0 in $O(N^2)$ time by eliminating duplicate elements at the outer iteration and inner pointer levels.
2. **Frequency Combinatorics on Multi-Element Tuples (3Sum Multiplicity)**: Evaluating all index triplets summing to target in $O(N + U^2)$ time using binomial coefficient combinations $\binom{c}{k}$.
3. **Upper-Bound Subarray Count (3Sum Smaller)**: Counting all triplets with sum strictly less than target in $O(N^2)$ time by observing that if $(L, R)$ satisfies the bound, all pairs $(L, k)$ for $L < k \le R$ also satisfy it.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#15** | 3Sum | Medium | $O(N^2)$ | $O(1)$ aux | Sorted Convergence with Dual In-Place Skip |
| **#923** | 3Sum With Multiplicity | Medium | $O(N + U^2)$ | $O(U)$ | Value-Domain Combinatorial Arithmetic |
| **#259** | 3Sum Smaller | Medium | $O(N^2)$ | $O(1)$ | Monotonic Interval Cardinality Accumulation |

---

## 💡 Algorithmic Deep-Dive

### 1. Interval Cardinality Accumulation (LC #259)
When array `nums` is sorted and index $i$ is fixed:
- Initialize $L = i + 1, R = N - 1$.
- Evaluate: $S = nums[i] + nums[L] + nums[R]$.
- If $S < \text{target}$:
  - Because `nums` is sorted ascendingly:
    $$nums[k] \le nums[R] \quad \forall k \in [L + 1 \dots R]$$
  - Therefore, for the current $i$ and $L$:
    $$nums[i] + nums[L] + nums[k] \le nums[i] + nums[L] + nums[R] < \text{target}$$
  - Exactly $(R - L)$ valid pairs exist for this $L$!
  - We add $(R - L)$ to our counter in $O(1)$ time and advance $L \leftarrow L + 1$.
- If $S \ge \text{target}$:
  - Decrement $R \leftarrow R - 1$ to reduce the maximum term.

### 2. Multiplicity Combinatorics (LC #923)
Given target $T$ and frequency array $C[0 \dots 100]$:
Iterate $0 \le x \le y \le 100$, setting $z = T - x - y$:
- If $z < y$ or $z > 100$, continue.
- Cases:
  1. $x == y == z$:
     $$\text{Count} += \binom{C[x]}{3} = \frac{C[x](C[x] - 1)(C[x] - 2)}{6}$$
  2. $x == y < z$:
     $$\text{Count} += \binom{C[x]}{2} \times C[z] = \frac{C[x](C[x] - 1)}{2} \times C[z]$$
  3. $x < y == z$:
     $$\text{Count} += C[x] \times \binom{C[y]}{2} = C[x] \times \frac{C[y](C[y] - 1)}{2}$$
  4. $x < y < z$:
     $$\text{Count} += C[x] \times C[y] \times C[z]$$
