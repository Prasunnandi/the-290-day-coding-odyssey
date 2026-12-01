# Day 31: Interval Overlaps & Mountain Scan

## 📌 Architectural Overview & Theme
Day 31 applies dual-pointer boundary sweeps to **sorted intervals**, **contiguous 1D topography**, and **bounded symmetry repair**:
1. **Lockstep Interval Endpoint Elimination (#986)**: Intersecting two disjoint sorted interval streams in $O(M + N)$ time by discarding whichever interval terminates first.
2. **Base-to-Peak-to-Valley Two-Pointer Segmentation (#845)**: Measuring the longest mountain subarray in a single $O(N)$ pass and $O(1)$ space by advancing the `base` pointer directly to the previous mountain's trailing valley `end`.
3. **Single-Deletion Symmetry Branching (#680)**: Detecting near-palindromes in $O(N)$ time by converging inward until the first mismatch and validating two $O(N)$ deletion branches (`left + 1` or `right - 1`).

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#986** | Interval List Intersections | Medium | $O(M + N)$ | $O(1)$ aux | Lockstep Earliest-Endpoint Pointer Elimination |
| **#845** | Longest Mountain in Array | Medium | $O(N)$ | $O(1)$ | Base-to-Peak-to-Valley Two-Pointer Scan |
| **#680** | Valid Palindrome II | Easy | $O(N)$ | $O(1)$ | Convergent Mismatch Branch Validation |

---

## 💡 Algorithmic Deep-Dive

### 1. Lockstep Interval Elimination Principle (#986)
Suppose interval $A_i = [a_1, a_2]$ and $B_j = [b_1, b_2]$ are being compared.
- Any overlap must span:
  $$\text{lo} = \max(a_1, b_1), \quad \text{hi} = \min(a_2, b_2)$$
- An intersection exists if and only if $\text{lo} \le \text{hi}$.
- Why can we safely advance whichever interval has the smaller right endpoint ($a_2 < b_2 \implies i++$, else $j++$)?
  - Because each list is **pairwise disjoint and sorted**, $B_{j+1}$ starts strictly after $b_2 > a_2$. Therefore $A_i$ can NEVER intersect $B_{j+1}, B_{j+2}, \dots$ and is completely exhausted!

### 2. Why Base-to-End Mountain Scan Never Rescans (#845)
Notice how consecutive mountains can share an endpoint (`[1, 3, 1, 4, 2]`: mountain 1 ends at index `2` with height `1`, and mountain 2 begins at index `2`!). Setting `base = max(end, base + 1)` preserves the shared boundary element when a full mountain was traversed, while advancing strictly forward on flat plateaus or half-mountains so each index is visited at most twice ($O(N)$).
