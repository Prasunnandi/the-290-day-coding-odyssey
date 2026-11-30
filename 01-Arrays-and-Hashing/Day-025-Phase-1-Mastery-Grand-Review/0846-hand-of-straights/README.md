# 0846. Hand of Straights

## Problem Description
Alice has some number of cards and she wants to rearrange the cards into groups so that each group is of size `groupSize`, and consists of `groupSize` consecutive cards.

Given an integer array `hand` where `hand[i]` is the value written on the $i^{\text{th}}$ card and an integer `groupSize`, return `true` if she can rearrange the cards, or `false` otherwise.

[LeetCode Problem Link](https://leetcode.com/problems/hand-of-straights/)

---

## 1. Algorithmic Principle: Smallest-Element Greedy Run Invariant

- If `len(hand) % groupSize != 0`, partition is impossible $\implies$ return `false`.
- The minimum card value $c$ in the multiset **must** serve as the starting card of some valid consecutive group $[c, c + 1, \dots, c + \text{groupSize} - 1]$.
- If it were not the start, there would have to be a card $c - 1$ in the multiset, which violates that $c$ is the global minimum.
- Algorithm:
  1. Build a frequency map of cards.
  2. Sort cards or unique keys.
  3. For each card $c$ with remaining count $> 0$:
     - Subtract $\text{count}[c]$ from each element in $[c \dots c + \text{groupSize} - 1]$.
     - If any element lacks sufficient count, return `false`.
  4. Return `true` if all cards are grouped.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N \log N)$ to sort keys/array, followed by $O(N)$ linear decrement checks.
- **Space Complexity:** $O(N)$ for the frequency map.
