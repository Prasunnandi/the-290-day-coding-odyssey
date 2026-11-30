# 0220. Contains Duplicate III

## Problem Description
You are given an integer array `nums` and two integers `indexDiff` and `valueDiff`.

Find a pair of indices `(i, j)` such that:
1. `i != j`,
2. `abs(i - j) <= indexDiff`.
3. `abs(nums[i] - nums[j]) <= valueDiff`.

Return `true` if such a pair exists, or `false` otherwise.

[LeetCode Problem Link](https://leetcode.com/problems/contains-duplicate-iii/)

---

## 1. Algorithmic Principle: Bucket Partitioning ($O(N)$ Time)

- A balanced BST (TreeSet) approach maintains window $k$ and queries floor/ceiling in $O(N \log k)$.
- **Linear-Time Bucket Sort:**
  - Define bucket width $w = \text{valueDiff} + 1$.
  - Map each number $x$ to bucket $\lfloor x / w \rfloor$.
  - By construction, any two elements inside the **same bucket** differ by at most $w - 1 = \text{valueDiff}$.
  - Any pair of elements in **adjacent buckets** ($b - 1$ or $b + 1$) may also satisfy the distance threshold.
  - Any pair in buckets $\ge 2$ units apart have difference $> \text{valueDiff}$.
- In each step:
  1. Check if `bucket_id` exists. If so, return `true`.
  2. Check `bucket_id - 1` and `bucket_id + 1`. If difference $\le \text{valueDiff}$, return `true`.
  3. Insert $x$ into `bucket_id`.
  4. If window size exceeds `indexDiff`, evict the oldest bucket.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ because hash map insertion, lookup, and deletion are $O(1)$ on average.
- **Space Complexity:** $O(\min(N, \text{indexDiff}))$ to maintain the sliding window hash map.
