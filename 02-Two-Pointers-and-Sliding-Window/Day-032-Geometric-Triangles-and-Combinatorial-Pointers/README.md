# Day 32: Geometric Triangles & Combinatorial Two Pointers

## 📌 Architectural Overview & Theme
Day 32 extends sorted two-pointer sweeps into **combinatorial batch counting** where each valid boundary match accounts for entire exponential or binomial subsets in $O(1)$ arithmetic time:
1. **Order-Invariant Subsequence Sum Counting (#1498)**: Counting non-empty subsequences satisfying $\min + \max \le \text{target}$ by sorting (since `min` and `max` depend only on membership, not relative order) and adding $2^{R - L} \pmod{10^9 + 7}$ per valid window.
2. **Sorted Triangle Inequality Batch Accumulation (#611)**: Fixing the largest side $c = nums[k]$ first so the 3 triangle inequalities collapse into the single condition $a + b > c$, enabling linear-time inner pointer sweeps.
3. **Frequency-Compressed Product Pair Counting (#1577)**: Compressing duplicate numbers into `(value, frequency)` sorted tuples and running converging two pointers against 64-bit squared targets ($x^2 = y \cdot z$).

*(Note on Roadmap Deduplication: `#18 4Sum` was previously solved on Day 20 and was replaced here with `#1498` to uphold zero-duplicate coverage across all 290 days.)*

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#1498** | Number of Subsequences That Satisfy the Given Sum Condition | Medium | $O(N \log N)$ | $O(N)$ | Sorted Window Binary Power Accumulation |
| **#611** | Valid Triangle Number | Medium | $O(N^2)$ | $O(1)$ aux | Largest-Side Anchored Two-Pointer Batch Count |
| **#1577** | Number of Ways Where Square Equals Product of Two Numbers | Medium | $O(U_1 U_2 + N \log N + M \log M)$ | $O(N + M)$ | Frequency-Compressed Sorted Product Pointers |

---

## 💡 Algorithmic Deep-Dive

### 1. Why Sorting Preserves Subsequence Validity (#1498)
Subsequences normally forbid reordering because relative sequence matters. However, the predicate:
$$\min(S) + \max(S) \le \text{target}$$
is **completely symmetric under permutation**! Whether we sort `nums` or keep original indices, the exact same subsets satisfy $\min(S) + \max(S) \le \text{target}$. Once sorted, if `nums[L] + nums[R] <= target`, anchoring `nums[L]` as guaranteed minimum allows **any subset** of the $(R - L)$ elements in $(L, R]$ to be included ($2^{R - L}$ subsequences).

### 2. Why Triangle Number Must Fix the Largest Side $c$ (#611)
Three positive sides $a \le b \le c$ form a non-degenerate triangle iff:
- $a + c > b$ (trivial since $c \ge b$ and $a > 0$)
- $b + c > a$ (trivial since $c \ge a$ and $b > 0$)
- $a + b > c$ (the **sole non-trivial constraint**!)

If we anchored the smallest side $a$ instead, comparing `nums[left] + nums[right]` against `nums[k]` breaks monotonicity because decreasing `right` decreases both $b$ AND $c$ simultaneously. Anchoring $c = \text{nums}[k]$ locks the right-hand side constant so `nums[left] + nums[right] > c` behaves monotonically just like 3Sum!
