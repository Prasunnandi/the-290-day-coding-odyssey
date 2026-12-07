# Day 37: Minimum Window & Deque Maximum

## 📌 Architectural Overview & Theme
Day 37 brings three iconic **Hard** sliding-window benchmarks covering minimum coverage substrings, monotonic deque extrema tracking, and multi-offset word-stride parsing:
1. **Minimal Greedy Contraction Coverage (#76)**: Expanding `right` until every required character frequency in `t` is satisfied (`formed == required`), then greedily shrinking `left` to tighten the minimal window substring in $O(|s| + |t|)$ time.
2. **Monotonic Decreasing Index Deque (#239)**: Maintaining sliding-window maxima in strictly $O(N)$ time by discarding expired front indices and weaker back elements that can never overtake the incoming `nums[i]`.
3. **Modulo-Offset Word-Stride Sliding Windows (#30)**: Grouping index searches across `word_len` equivalence classes so multi-word permutations match in linear $O(N)$ amortized time instead of restarting per character.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#76** | Minimum Window Substring | Hard | $O(|s| + |t|)$ | $O(|\Sigma|)$ | Frequency Satisfaction & Greedy Left Contraction |
| **#239** | Sliding Window Maximum | Hard | $O(N)$ | $O(k)$ | Monotonic Decreasing Index Deque |
| **#30** | Substring with Concatenation of All Words | Hard | $O(N)$ | $O(M)$ | Word-Stride Offset Multi-Window Sliding |

---

## 💡 Monotonic Deque Invariant (#239)

```mermaid
flowchart LR
    A["Incoming nums[i]"] --> B["Pop front if idx <= i - k (Expired)"]
    B --> C["Pop back while nums[dq.back] <= nums[i] (Dominated)"]
    C --> D["Push i to back"]
    D --> E["Window Max = nums[dq.front]"]
```

Why is dropping smaller elements behind `nums[i]` completely lossless?
Because `nums[i]` both **exceeds or equals** those earlier values **and** stays inside subsequent sliding windows **longer** than any earlier index `j < i`. Once `nums[i]` arrives, no future window containing both `j` and `i` can ever have `nums[j]` as its unique maximum!
