# 0011. Container With Most Water

## Problem Description
You are given an integer array `height` of length `n`. There are `n` vertical lines drawn such that the two endpoints of the $i^{\text{th}}$ line are `(i, 0)` and `(i, height[i])`.

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return *the maximum amount of water a container can store*.

[LeetCode Problem Link](https://leetcode.com/problems/container-with-most-water/)

---

## 1. Algorithmic Principle: Greedy Bottleneck Invariant

- Width between lines is maximized at the extremes: `left = 0, right = n - 1`.
- Capacity is constrained by the shorter of the two lines:
  $$\text{Area} = (\text{right} - \text{left}) \times \min(\text{height}[\text{left}], \text{height}[\text{right}])$$
- To explore configurations that could yield larger area, we MUST find a taller boundary.
- If `height[left] < height[right]`, moving `right` inward only decreases width without any possibility of increasing height past `height[left]`.
- Thus, the only move that can possibly improve the result is `left++`.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N)$ single pass as `left` and `right` converge.
- **Space Complexity:** $O(1)$ constant auxiliary memory.
