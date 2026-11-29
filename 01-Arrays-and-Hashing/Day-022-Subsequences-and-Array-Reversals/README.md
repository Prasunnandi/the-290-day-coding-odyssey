# Day 22: Subsequences & Array Reversals

## 📌 Architectural Overview & Theme
Day 22 tackles fundamental array state-transformations, greedily tracked subsequence invariants, and in-place cyclic shifting without auxiliary memory allocation:
1. **Doubled Array Pairing via Frequency Maps**: Reconstructing original array states using monotonic sorting and greedy smallest-element pairing.
2. **Greedy State Machine for Monotonic Subsequences**: Detecting 3-element strictly increasing subsequences ($i < j < k$ with $nums[i] < nums[j] < nums[k]$) in $O(N)$ time and $O(1)$ space using dual minimum trackers.
3. **Three-Way Array Reversal for Cyclic Rotations**: Shifting an array right by $k$ positions in-place ($O(1)$ space) by inverting the global sequence and then locally restoring sub-segment orientations.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#2007** | Find Original Array From Doubled Array | Medium | $O(N \log N)$ | $O(N)$ | Frequency Tabulation & Greedy Smallest Match |
| **#334** | Increasing Triplet Subsequence | Medium | $O(N)$ | $O(1)$ | Dual-Barrier Greedy State Machine |
| **#189** | Rotate Array | Medium | $O(N)$ | $O(1)$ | Three-Way In-Place Symmetry Inversion |

---

## 💡 Algorithmic Deep-Dive

### 1. Dual-Barrier Greedy State Machine (LC #334)
Tracking the existence of $nums[i] < nums[j] < nums[k]$ without sorting or $O(N^2)$ nested scans:
- Maintain two thresholds:
  - `first`: Smallest value observed so far.
  - `second`: Smallest value observed that is strictly greater than some prior `first`.
- When encountering element `x`:
  1. `if x <= first: first = x`
  2. `elif x <= second: second = x`
  3. `else: return True` (Since `x > second`, and `second` was guaranteed to have a smaller element before it, a valid triplet exists!)

### 2. Three-Way Reversal Theorem (LC #189)
To rotate array $A$ of size $n$ by $k$ positions right:
Decompose $A$ into prefix $X$ of length $n - k$ and suffix $Y$ of length $k$:
$$A = X \cdot Y$$
Right rotation by $k$ steps yields:
$$\text{Rotated}(A) = Y \cdot X$$
Using the reversal algebraic identity:
$$\text{Reverse}(A) = \text{Reverse}(X \cdot Y) = Y^R \cdot X^R$$
Reversing the first $k$ elements ($Y^R$) and the remaining $n - k$ elements ($X^R$) gives:
$$(Y^R)^R \cdot (X^R)^R = Y \cdot X$$
All performed in $O(N)$ time and strictly $O(1)$ auxiliary space.
