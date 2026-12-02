# 0904. Fruit Into Baskets

## Problem Description
You are visiting a farm that has a single row of fruit trees arranged from left to right. The trees are represented by an integer array `fruits` where `fruits[i]` is the **type** of fruit the $i^{\text{th}}$ tree produces.

You have **two baskets**, and each basket can only hold a **single type** of fruit. Starting from any tree of your choice, you must pick **exactly one fruit from every tree** while moving to the right until you reach a tree with a fruit that cannot fit in your baskets.

Return *the **maximum** number of fruits you can pick*.

[LeetCode Problem Link](https://leetcode.com/problems/fruit-into-baskets/)

---

## 1. Approaches Evolution: Brute Force $\to$ At-Most-2-Distinct Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Start at every index `i`, scan right with a `Set` until `size > 2`. | $O(N^2)$ | $O(1)$ | Redundant restarts on repeated streaks. |
| **Optimal Sliding Window** | Expand `right`; shrink `left` while distinct key count `> 2`, deleting keys with count `0`. | $O(N)$ | $O(1)$ | Hash map stores at most 3 keys; each element enters & exits at most once. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Init basket = {}, left = 0, maxFruits = 0"] --> B["Loop right, fruit over fruits"]
    B --> C["basket[fruit]++"]
    C --> D{"len(basket) > 2 ?"}
    D -- Yes --> E["Decrement basket[fruits[left]]<br/>Delete if 0, left++"]
    E --> D
    D -- No --> F["maxFruits = max(maxFruits, right - left + 1)"]
    F --> G{"More trees?"}
    G -- Yes --> B
    G -- No --> H["Return maxFruits"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized linear time across both pointers.
- **Space Complexity:** $O(1)$ because the map never holds more than 3 keys simultaneously.
