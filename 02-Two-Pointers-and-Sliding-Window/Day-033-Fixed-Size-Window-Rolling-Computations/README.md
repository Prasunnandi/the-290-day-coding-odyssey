# Day 33: Fixed-Size Window Rolling Computations

## 📌 Architectural Overview & Theme
Today transitions Phase 2 from Two Pointers into **Fixed-Size Sliding Windows** — the foundational pattern for streaming telemetry, signal smoothing, and fixed-length substring metrics.

When a subarray or substring constraint has an invariant width $k$:
1. Computing a metric across $[i, i + k - 1]$ shares $(k - 1)$ identical elements with $[i + 1, i + k]$.
2. Instead of $O(N \cdot k)$ redundant recomputation, an $O(1)$ **delta transition** (`add incoming right, remove outgoing left`) reduces total complexity to strictly $O(N)$ linear time and $O(1)$ space.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#643** | Maximum Average Subarray I | Easy | $O(N)$ | $O(1)$ | Fixed-$k$ Rolling Window Sum |
| **#1343** | Number of Sub-arrays of Size K and Average >= Threshold | Medium | $O(N)$ | $O(1)$ | Integer Product Scaling (`k * threshold`) Window |
| **#1456** | Maximum Number of Vowels in a Substring of Given Length | Medium | $O(N)$ | $O(1)$ | Boolean Characteristic Rolling Window + Early Exit |

---

## 💡 Rolling Delta Mechanics

```mermaid
flowchart LR
    subgraph Window Transition["O(1) Fixed Window Slide"]
        Out["Outgoing Left: nums[i - k] (-1)"] --> State["Maintain Current Window Metric"]
        In["Incoming Right: nums[i] (+1)"] --> State
        State --> Result["Update Global Max / Counter"]
    end
```

### Avoiding Floating-Point Drift (#643 & #1343)
- Division introduces floating-point rounding inaccuracy and extra ALU cycles on every iteration.
- In **#643**, maximize integer sum first; perform exactly **one** division `max_sum / k` upon return.
- In **#1343**, rewrite $\frac{\text{sum}}{k} \ge \text{threshold}$ algebraically as $\text{sum} \ge k \times \text{threshold}$ so the loop remains purely integer!
