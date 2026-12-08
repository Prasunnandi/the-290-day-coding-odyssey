# Day 42: Monotonic Deque Shortest Subarray & Extremum Tracking

## 📌 Architectural Overview & Theme
Day 42 dives deep into **Monotonic Deque** window optimization — extending two-pointer reasoning to arrays containing **negative numbers**, **bounded range spreads**, and **2D geometric objective equations**:
1. **Monotonic Increasing Prefix Deque (#862)**: Restoring linear $O(N)$ sliding-window search for shortest subarray sum $\ge k$ even when negative numbers destroy sum monotonicity.
2. **Dual Min-Max Monotonic Deques (#1438)**: Tracking both sliding window minimum and maximum simultaneously in $O(N)$ time so subarray spread (`max - min <= limit`) maintains linear-time convergence.
3. **Algebraically Factored Equation Deque (#1499)**: Splitting $y_i + y_j + |x_i - x_j|$ over $x$-sorted points into $(x_j + y_j) + (y_i - x_i)$ so a single monotonic decreasing deque resolves the optimal prior point within distance $x_j - x_i \le k$.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#862** | Shortest Subarray with Sum at Least K | Hard | $O(N)$ | $O(N)$ | Monotonic Increasing Prefix-Sum Deque |
| **#1438** | Longest Continuous Subarray With Absolute Diff <= Limit | Medium | $O(N)$ | $O(N)$ | Dual Decreasing-Max & Increasing-Min Deques |
| **#1499** | Max Value of Equation | Hard | $O(N)$ | $O(N)$ | Algebraic Term Separation + Decreasing Deque |
