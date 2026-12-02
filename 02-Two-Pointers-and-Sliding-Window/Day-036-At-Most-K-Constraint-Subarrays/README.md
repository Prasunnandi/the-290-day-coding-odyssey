# Day 36: At-Most-K Constraint Subarrays

## 📌 Architectural Overview & Theme
Today solidifies the canonical **At-Most-K Resource-Budget Sliding Window** template across distinct types, numerical ASCII budgets, and mandatory single deletions:
1. **Bounded Cardinality Window (#904)**: Maintaining at most $K = 2$ distinct fruit types inside a dynamic window using an amortized frequency hash map ($O(N)$ time, $O(1)$ space).
2. **Prefix-Free Character Transformation Budget (#1208)**: Sustaining a running cumulative transformation cost $\le \text{maxCost}$ in $O(1)$ space by computing character ASCII deltas on the fly instead of materializing an $O(N)$ difference array.
3. **Mandatory Single-Element Deletion Window (#1493)**: Finding the longest subarray containing **at most 1 zero**, carefully measuring `right - left` instead of `right - left + 1` to account for the mandatory deletion even when zero `'0'`s appear.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#904** | Fruit Into Baskets | Medium | $O(N)$ | $O(1)$ | At-Most-2-Distinct-Keys Map Contraction |
| **#1208** | Get Equal Substrings Within Budget | Medium | $O(N)$ | $O(1)$ | On-the-Fly ASCII Cost Budget Window |
| **#1493** | Longest Subarray of 1's After Deleting One Element | Medium | $O(N)$ | $O(1)$ | At-Most-1-Zero Mandatory Deletion Window |

---

## 💡 Universal At-Most-K Window Template

```mermaid
flowchart TD
    A["Expand right boundary: ingest nums[right] into window state"] --> B{"Window violates K budget?"}
    B -- Yes --> C["Evict nums[left] from window state<br/>left++"]
    C --> B
    B -- No --> D["Update best answer using current valid window span"]
    D --> E{"right < N - 1 ?"}
    E -- Yes --> A
    E -- No --> F["Return best answer"]
```
Since `left` and `right` each advance strictly forward at most $N$ times across the entire execution, nested `for right` + `while invalid` loops execute in guaranteed **$O(2N) = O(N)$ amortized linear time**.
