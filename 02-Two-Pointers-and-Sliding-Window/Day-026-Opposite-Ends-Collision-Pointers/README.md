# Day 26: Opposite-Ends Collision Pointers

## 📌 Architectural Overview & Theme
Today marks the start of **Phase 2: Two Pointers & Sliding Window**!
Phase 2 focuses on dimensionality reduction and interval bounding by establishing pointer invariants across 1D data structures.
Today introduces the **Opposite-Ends Collision Pointer** paradigm:
1. **Inward-Converging Symmetry Invariant**: Validating bidirectional palindromic structure while dynamically filtering non-alphanumeric noise in $O(N)$ time and $O(1)$ space.
2. **Monotonic Ordered Search via Bilateral Convergence**: Eliminating the $O(N)$ hash-table space requirement of standard Two Sum by exploiting sorted array order ($O(N)$ time, $O(1)$ space).
3. **In-Place Dual-Index Element Swapping**: Reversing sequences symmetrically with head-tail convergence without auxiliary buffer allocation.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#125** | Valid Palindrome | Easy | $O(N)$ | $O(1)$ | Dual-Pointer Inward Filtered Convergence |
| **#167** | Two Sum II - Input Array Is Sorted | Medium | $O(N)$ | $O(1)$ | Bilateral Monotonic Target Convergence |
| **#344** | Reverse String | Easy | $O(N)$ | $O(1)$ | In-Place Symmetrical Element Swapping |

---

## 💡 Algorithmic Deep-Dive

### 1. Monotonic Search Space Reduction (LC #167)
In an array sorted non-decreasingly, let candidate indices be $L = 0, R = N - 1$:
$$\text{Sum} = nums[L] + nums[R]$$
- If $\text{Sum} == \text{target}$: Optimal pair located!
- If $\text{Sum} < \text{target}$:
  - Since $nums[R]$ is the maximum available number in the active range, pairing $nums[L]$ with ANY other element $R' < R$ would yield an even smaller sum:
    $$nums[L] + nums[R'] \le nums[L] + nums[R] < \text{target}$$
  - Hence, index $L$ cannot possibly be part of any solution. It is safely eliminated: $L \leftarrow L + 1$.
- If $\text{Sum} > \text{target}$:
  - Similarly, pairing $nums[R]$ with ANY element $L' > L$ would exceed target.
  - Hence, index $R$ is safely eliminated: $R \leftarrow R - 1$.
- The search space shrinks by 1 element every step $\implies O(N)$ guaranteed time.
