# Day 40: Circular & Greedy Sliding Window

## 📌 Architectural Overview & Theme
Day 40 unifies **greedy salvage windows**, **sorted cost-area expansion**, and **circular wrap-around inversions** via sliding windows:
1. **Baseline + Salvage Window Separation (#1052)**: Separating invariant non-grumpy satisfied customers from the grumpy subset (`grumpy[i] == 1`) so a fixed-width `minutes` sliding window recovers the maximum lost customers in one pass.
2. **Sorted Elevation Area-Budget Window (#1838)**: Sorting elements ascending so elevating all elements inside `[left .. right]` to match `nums[right]` incurs an incremental cost area `nums[right] * width - window_sum <= k` in $O(N \log N)$ time.
3. **Circular Dual-End Inversion (#1423)**: Taking $k$ cards from front/back edges leaves a contiguous interior gap of length $(N - k)$; minimizing that interior window sum maximizes the dual-end score in $O(N)$ time and $O(1)$ space.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#1052** | Grumpy Bookstore Owner | Medium | $O(N)$ | $O(1)$ | Baseline + Fixed-Width Salvage Window |
| **#1838** | Frequency of the Most Frequent Element | Medium | $O(N \log N)$ | $O(1)$ aux | Sorted Target-Area Budget Sliding Window |
| **#1423** | Maximum Points You Can Obtain from Cards | Medium | $O(N)$ | $O(1)$ | Complementary Interior Min-Sum Fixed Window |

---

## 💡 Sorted Area-Budget Geometry (#1838)

```mermaid
flowchart LR
    A["Sorted Segment nums[left ... right]"] --> B["Rectangular Ceiling Area:<br/>nums[right] * (right - left + 1)"]
    B --> C["Subtract Existing Prefix Area:<br/>- windowSum"]
    C --> D{"Operations Needed <= k ?"}
    D -- Yes --> E["Expand right<br/>Update maxFreq"]
    D -- No --> F["Evict nums[left]<br/>left++"]
```
Since we can only **increment** numbers (+1 per operation), the optimal target value for any contiguous sorted block `[left .. right]` must be its rightmost maximum element `nums[right]`, keeping the budget equation strictly $O(1)$ to evaluate per slide!
