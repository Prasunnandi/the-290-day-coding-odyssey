# 0259. 3Sum Smaller

## Problem Description
Given an array of `n` integers `nums` and an integer `target`, find the number of index triplets `(i, j, k)` with `0 <= i < j < k < n` that satisfy the condition `nums[i] + nums[j] + nums[k] < target`.

[LeetCode Problem Link](https://leetcode.com/problems/3sum-smaller/)

---

## 1. Algorithmic Principle: Cardinality Batch Addition

- Sort `nums` in ascending order.
- For each fixed anchor $i$ from $0$ to $N - 3$:
  - Set `left = i + 1, right = n - 1`.
  - While `left < right`:
    - If `nums[i] + nums[left] + nums[right] < target`:
      - Because `nums` is sorted, replacing `right` with any index $k$ such that $\text{left} < k \le \text{right}$ guarantees:
        $$\text{nums}[i] + \text{nums}[\text{left}] + \text{nums}[k] \le \text{nums}[i] + \text{nums}[\text{left}] + \text{nums}[\text{right}] < \text{target}$$
      - There are exactly $(\text{right} - \text{left})$ such valid pairs for the current `left`.
      - Add $(\text{right} - \text{left})$ to total count in $O(1)$ batch time.
      - Increment `left++` to search for larger pairs.
    - Else:
      - Sum is $\ge \text{target}$; decrement `right--` to reduce sum.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N^2)$ due to $N$ outer iterations each performing a linear two-pointer scan.
- **Space Complexity:** $O(1)$ strictly in-place.
