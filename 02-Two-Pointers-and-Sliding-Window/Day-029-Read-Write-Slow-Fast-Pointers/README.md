# Day 29: Slow/Fast Read-Write Pointers

## 📌 Architectural Overview & Theme
In-place array compaction eliminates $O(N)$ auxiliary allocation by decoupling **exploration** (`read` pointer) from **commitment** (`write` pointer) within the same contiguous memory buffer.

Today establishes the foundational **Same-Direction Read-Write Two-Pointer Invariant**:
1. **Strict Uniqueness Compaction (#26)**: Retaining one copy per distinct value in sorted order by comparing `nums[read]` against the last written element `nums[write - 1]`.
2. **Generalized $K$-Allowance Compaction (#80)**: Extending the invariant cleanly to retain at most $K$ identical sorted copies by comparing `nums[read]` against `nums[write - K]`.
3. **Target Value Filtering & Sparse Swap Optimization (#27)**: Partitioning out unwanted elements in-place, analyzing both order-preserving compaction and $O(\text{removals})$ sparse boundary swaps.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#26** | Remove Duplicates from Sorted Array | Easy | $O(N)$ | $O(1)$ | Slow/Fast Read-Write Uniqueness Invariant |
| **#80** | Remove Duplicates from Sorted Array II | Medium | $O(N)$ | $O(1)$ | Generalized $K$-Window Write-Lookback Invariant |
| **#27** | Remove Element | Easy | $O(N)$ | $O(1)$ | Read-Write Filtering / Sparse Tail-Swap Compaction |

---

## 💡 Pattern Architecture & Generalized Invariant

```mermaid
flowchart LR
    subgraph Buffer["Array Memory Buffer (In-Place)"]
        A["[0 ... write - 1]<br/>Valid Compacted Prefix"]
        B["[write ... read - 1]<br/>Overwritable Stale Region"]
        C["[read ... N - 1]<br/>Unexplored Input Suffix"]
    end
    A --> B --> C
```

### Universal $K$-Sorted Deduplication Theorem (#26 $\to$ #80)
When keeping at most $k$ copies of any sorted value ($k = 1$ for `#26`, $k = 2$ for `#80`):
- For the first $k$ elements (`write < k`), they can always be written unconditionally because no value can exceed $k$ occurrences yet.
- For any subsequent candidate `val = nums[read]`:
  - Since the compacted prefix `nums[0 .. write - 1]` is sorted non-decreasingly, `nums[write - k] <= nums[write - k + 1] <= ... <= nums[write - 1]`.
  - If `val == nums[write - k]`, then all $k$ previous slots from `write - k` through `write - 1` must equal `val`! Writing `val` would create $(k + 1)$ copies, violating the invariant.
  - Conversely, if `val != nums[write - k]` (meaning `val > nums[write - k]`), fewer than $k$ copies exist in the trailing window. Thus, writing `nums[write] = val; write += 1` preserves both sorted order and the $\le k$ multiplicity constraint.
