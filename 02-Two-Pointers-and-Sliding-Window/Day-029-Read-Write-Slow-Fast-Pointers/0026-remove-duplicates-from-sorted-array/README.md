# 0026. Remove Duplicates from Sorted Array

## Problem Description
Given an integer array `nums` sorted in **non-decreasing order**, remove the duplicates **in-place** such that each unique element appears only **once**. The **relative order** of the elements should be kept the **same**.

Return `k` after placing the final result in the first `k` slots of `nums`.

[LeetCode Problem Link](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

---

## 1. Approaches Evolution: Brute Force $\to$ Optimal

| Approach | Strategy | Time Complexity | Space Complexity | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Insert elements into an ordered set/list, then copy back into `nums`. | $O(N)$ | $O(N)$ | Violates $O(1)$ in-place constraint. |
| **Optimal** | Maintain a slow `write` pointer and fast `read` pointer over `nums`. | $O(N)$ | $O(1)$ | Overwrites duplicates cleanly in a single pass. |

### Slow/Fast Pointer Invariant
- Index `0` is guaranteed to remain at `nums[0]`. Initialize `write = 1`.
- Iterate `read` from `1` to `n - 1`:
  - Because `nums` is sorted, all duplicates are adjacent.
  - Whenever `nums[read] != nums[write - 1]`, we have discovered a strictly larger unique value.
  - Copy it into `nums[write]` and advance `write += 1`.

---

## 2. Visual Flow & State Trace

```mermaid
flowchart TD
    A["Initialize write = 1"] --> B["Loop read from 1 to N - 1"]
    B --> C{"nums[read] != nums[write - 1] ?"}
    C -- Yes --> D["nums[write] = nums[read]<br/>write++"]
    C -- No --> E["Skip duplicate"]
    D --> F{"More elements?"}
    E --> F
    F -- Yes --> B
    F -- No --> G["Return write"]
```

**Trace on `nums = [0, 0, 1, 1, 2]`:**
- `read=1`: `nums[1]=0 == nums[0]=0` $\to$ skip (`write=1`)
- `read=2`: `nums[2]=1 != nums[0]=0` $\to$ `nums[1]=1`, `write=2` (`[0, 1, 1, 1, 2]`)
- `read=3`: `nums[3]=1 == nums[1]=1` $\to$ skip (`write=2`)
- `read=4`: `nums[4]=2 != nums[1]=1` $\to$ `nums[2]=2`, `write=3` (`[0, 1, 2, 1, 2]`)
- **Return:** `3`, unique prefix `[0, 1, 2]`.

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because `read` scans each element once.
- **Space Complexity:** $O(1)$ strictly in-place.
