# 2260. Minimum Consecutive Cards to Pick Up

## Problem Description
You are given an integer array `cards` where `cards[i]` represents the **value** of the $i^{\text{th}}$ card. A pair of cards are **matching** if the cards have the **same** value.

Return *the **minimum** number of **consecutive** cards you have to pick up to have a pair of matching cards among the picked cards*. If it is impossible to have matching cards, return `-1`.

[LeetCode Problem Link](https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/)

---

## 1. Approaches Evolution: Brute Force $\to$ `lastSeen` Distance Hash Map

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | For each card, scan right until a duplicate appears. | $O(N^2)$ | $O(1)$ | Quadratic worst case. |
| **Optimal Hash Map** | Store latest index `lastSeen[card]`; minimum span uses consecutive matches `i - lastSeen[card] + 1`. | $O(N)$ | $O(U)$ | Single linear pass; handles any integer scale cleanly. |

---

## 2. Mermaid Flow

```mermaid
flowchart TD
    A["lastSeen = {}, minPickup = INF"] --> B["Loop i, card over cards"]
    B --> C{"card in lastSeen ?"}
    C -- Yes --> D["minPickup = min(minPickup, i - lastSeen[card] + 1)"]
    C -- No --> E["No prior match"]
    D --> F["lastSeen[card] = i"]
    E --> F
    F --> G{"More cards?"}
    G -- Yes --> B
    G -- No --> H["Return -1 if INF else minPickup"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear pass.
- **Space Complexity:** $O(U)$ where $U$ is unique card values.
