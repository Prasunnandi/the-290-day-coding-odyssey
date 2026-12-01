# 0080. Remove Duplicates from Sorted Array II

## Problem Description
Given an integer array `nums` sorted in **non-decreasing order**, remove some duplicates **in-place** such that each unique element appears **at most twice**. The **relative order** of the elements should be kept the **same**.

Return `k` after placing the final result in the first `k` slots of `nums`. Do not allocate extra space for another array; modify the input array **in-place** with $O(1)$ extra memory.

[LeetCode Problem Link](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/)

---

## 1. Approaches Evolution: Counter Reset $\to$ Generalized Lookback

| Approach | Strategy | Time | Space | Tradeoff |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Hash map counting occurrences up to 2, rebuild array. | $O(N)$ | $O(N)$ | Violates $O(1)$ space requirement. |
| **Explicit Streak State** | Track `prev` value + `streak` count (`<= 2`), overwrite sequentially. | $O(N)$ | $O(1)$ | Requires extra state variables and edge-case branches. |
| **Optimal Lookback** | Accept `num` if `write < 2` or `num != nums[write - 2]`. | $O(N)$ | $O(1)$ | Generalizes directly to **at most $K$ duplicates** (`write - k`). |

### Why Comparing Against `nums[write - 2]` Works
Because the committed prefix `nums[0 .. write - 1]` is maintained in non-decreasing sorted order:
- If `num == nums[write - 2]`, monotonicity forces:
  $$nums[write - 2] \le nums[write - 1] \le num = nums[write - 2]$$
- Therefore `nums[write - 2] == nums[write - 1] == num` — meaning two copies of `num` already occupy the end of the compacted prefix!
- If `num != nums[write - 2]`, at most one copy of `num` can exist at `nums[write - 1]`, so committing `num` is always valid.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Initialize write = 0"] --> B["Iterate num through nums"]
    B --> C{"write < 2 OR num != nums[write - 2] ?"}
    C -- Yes --> D["nums[write] = num<br/>write++"]
    C -- No --> E["Skip extra duplicate (>= 3rd copy)"]
    D --> F{"More elements?"}
    E --> F
    F -- Yes --> B
    F -- No --> G["Return write"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ single linear pass.
- **Space Complexity:** $O(1)$ strictly in-place.
