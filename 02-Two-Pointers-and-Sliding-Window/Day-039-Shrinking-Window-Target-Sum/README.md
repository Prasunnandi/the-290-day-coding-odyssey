# Day 39: Shrinking & Complement Target-Sum Windows

## 📌 Architectural Overview & Theme
Picking elements independently from **both ends** (left prefix + right suffix) breaks contiguous window assumptions unless we invert the perspective:
> **Complementary Middle Window Principle:** Selecting a prefix $[0 \dots i]$ and suffix $[j \dots N - 1]$ is strictly isomorphic to finding a single contiguous **middle window** $[i + 1 \dots j - 1]$ to **exclude**!

Today applies shrinking/complement sliding windows across target sums and unique fixed-width sum windows:
1. **Complement Middle Target Sum (#1658)**: Finding the longest contiguous interior subarray summing to `total_sum - x` in $O(N)$ time and $O(1)$ space instead of maintaining prefix-suffix hash maps.
2. **Complement Character Budget (#2516)**: Maximizing the skipped interior substring where no letter count exceeds `total[c] - k` in $O(N)$ time and $O(1)$ space.
3. **Distinct Fixed-Width Sum Maximization (#2461)**: Tracking rolling 64-bit sums alongside hash map distinctness (`len(freq) == k`) in $O(N)$ time.

*(Note on Roadmap Deduplication: `#209` and `#713` were already solved on Day 11 and were upgraded here to `#2516` and `#2461` to enforce zero duplicate problems.)*

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#1658** | Minimum Operations to Reduce X to Zero | Medium | $O(N)$ | $O(1)$ | Complement Interior Subarray Target Sum |
| **#2516** | Take K of Each Character From Left and Right | Medium | $O(N)$ | $O(1)$ | Complement Middle Substring Frequency Ceiling |
| **#2461** | Maximum Sum of Distinct Subarrays With Length K | Medium | $O(N)$ | $O(k)$ | Fixed-K Rolling Sum + Distinctness Map |

---

## 💡 Complement Window Inversion (#1658 & #2516)

```mermaid
flowchart LR
    subgraph Array["Total Array Span [0 ... N - 1]"]
        Left["Taken Prefix<br/>[0 ... L - 1]"] --> Middle["MAXIMIZE Skipped Middle<br/>Sum == Total - X"]
        Middle --> Right["Taken Suffix<br/>[R + 1 ... N - 1]"]
    end
```
Because minimizing `len(Prefix) + len(Suffix)` equals maximizing `len(Middle) = N - (len(Prefix) + len(Suffix))`, a dual-ended picking problem converts into a single-pass contiguous sliding window!
