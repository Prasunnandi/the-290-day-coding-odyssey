# Day 35: Dynamic Expanding & Contracting Windows

## 📌 Architectural Overview & Theme
Unlike fixed-width windows (Days 33–34), dynamic sliding windows adaptively **expand** (`right++`) to maximize valid subarray coverage and **contract** (`left++`) whenever a validity invariant is violated.

Today masters two elite dynamic-window invariants:
1. **Last-Seen Index Jump-Pointer (#3)**: Jumping `left` directly past the previous collision index (`left = max(left, last_seen[ch] + 1)`) in $O(1)$ instead of deleting characters one-by-one.
2. **Non-Shrinking Monotonic Max-Frequency Window (#424 & #2024)**: Tracking the historical peak dominant character frequency `max_freq` so window length only shifts forward whenever a constraint `(window_len - max_freq) > k` occurs — proving that `max_freq` never needs to be recomputed downward during window shifts!

*(Note on Roadmap Deduplication: `#1004 Max Consecutive Ones III` was previously solved on Day 11 and was replaced here with `#2024 Maximize the Confusion of an Exam` to preserve 100% unique coverage.)*

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#3** | Longest Substring Without Repeating Characters | Medium | $O(N)$ | $O(\min(N, \Sigma))$ | Jump-Pointer Last-Seen Index Window |
| **#424** | Longest Repeating Character Replacement | Medium | $O(N)$ | $O(1)$ | Non-Shrinking Monotonic Max-Frequency Window |
| **#2024** | Maximize the Confusion of an Exam | Medium | $O(N)$ | $O(1)$ | Binary Majority Flip Dynamic Window |

---

## 💡 Why `max_freq` Never Needs Updating on Contraction (#424 & #2024)
Suppose the longest valid window discovered so far has length $L$, requiring a dominant character count of at least $L - k$:
- Could a new valid window of length $L' > L$ have a **smaller** dominant frequency than `max_freq`?
- No! For a window of length $L + 1$ to be valid with at most $k$ replacements, its dominant character frequency must be at least $(L + 1) - k > L - k = \text{max\_freq}$ (wait: strict increase needed!).
- Hence, shifting `left++` by 1 while keeping `max_freq` monotonic freezes the candidate size at $L$ until a new letter truly breaks the historical `max_freq` ceiling!
