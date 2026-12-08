# Day 45: Phase 2 Grand Review — Sliding Window & Two Pointers Mastery

## 📌 Architectural Overview & Theme
Day 45 culminates **Phase 2: Two Pointers & Sliding Window** (Days 26–45, 60 problems) with three advanced problems that combine multiple Phase 2 invariants into unified linear-time solutions:
1. **Monotonic Deque + Running Cost Window (#2398)**: Combining a monotonic decreasing deque (`max(chargeTimes)`) with a linear rolling sum (`sum(runningCosts)`) to enforce non-linear cost bounds `max + k * sum <= budget` in $O(N)$ time.
2. **Three-Barrier Position Tracking (#2444)**: Counting subarrays with exact `min == minK` and `max == maxK` in $O(N)$ time and strictly $O(1)$ space by computing `max(0, min(lastMin, lastMax) - badIdx)` per endpoint!
3. **Constrained Unique-Alphabet Sliding Window (#395)**: Restoring window monotonicity for lower-bound multiplicity constraints (`freq >= k`) by parameterizing over exact unique-character counts `1 .. 26` ($O(26 \cdot N) = O(N)$ time, $O(1)$ space).

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#2398** | Maximum Number of Robots Within Budget | Hard | $O(N)$ | $O(N)$ | Monotonic Max Deque + Rolling Sum Window |
| **#2444** | Count Subarrays With Fixed Bounds | Hard | $O(N)$ | $O(1)$ | Three-Barrier Position Tracking |
| **#395** | Longest Substring with At Least K Repeating Characters | Medium | $O(26 \cdot N)$ | $O(1)$ | Fixed-Unique-Cardinality Window Enumeration |

---

## 💡 Phase 2 Pattern Synthesis Diagram

```mermaid
flowchart TD
    Root["Phase 2: Two Pointers & Sliding Window Mastery"] --> A["Fixed-Width Windows<br/>(#643, #567, #438, #187, #2461)"]
    Root --> B["AtMost(K) - AtMost(K - 1)<br/>(#992, #1248, #930)"]
    Root --> C["Monotonic Deque Windows<br/>(#239, #862, #1438, #1499, #2398)"]
    Root --> D["Three-Barrier & Unique-Bound Tricks<br/>(#2444, #395, #1163, #792)"]
```
