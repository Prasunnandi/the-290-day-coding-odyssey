# 0554. Brick Wall

## Problem Description
There is a rectangular brick wall in front of you with `n` rows of bricks. The $i^{\text{th}}$ row has some number of bricks each of the same height (i.e., one unit tall) but they can be of different widths. The total width of each row is the same.

Draw a vertical line from the top to the bottom and cross the least bricks. If your line goes through the edge of a brick, then the brick is not considered as crossed. You cannot draw a line just along one of the two vertical edges of the wall.

Given the 2D array `wall`, return *the minimum number of crossed bricks after drawing such a vertical line*.

[LeetCode Problem Link](https://leetcode.com/problems/brick-wall/)

---

## 1. Algorithmic Principle: Dual Gap Maximization

- Any vertical line cut across $H$ rows crosses either a brick body or a brick junction (gap).
  $$\text{Bricks Cut} = H - \text{Gaps Aligned}$$
- To minimize cuts, maximize the number of aligned gaps.
- Compute the cumulative sum across each row excluding the final element (since the outer perimeter is prohibited).
- Record each prefix sum in a frequency map `gap_counts[prefix]++`.
- The maximum count $\max(\text{gap\_counts.values()})$ gives the maximum number of rows bypassed.
- $\text{Answer} = H - \max(\text{gaps})$.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(\text{Total Bricks})$ because each brick width is processed once.
- **Space Complexity:** $O(W)$ where $W$ is the number of unique vertical seam positions.
