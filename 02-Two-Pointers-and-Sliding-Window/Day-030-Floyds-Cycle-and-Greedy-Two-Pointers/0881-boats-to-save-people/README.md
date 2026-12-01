# 0881. Boats to Save People

## Problem Description
You are given an array `people` where `people[i]` is the weight of the $i^{\text{th}}$ person, and an **infinite number of boats** where each boat can carry a maximum weight of `limit`. Each boat carries **at most two people** at the same time, provided the sum of the weight of those people is at most `limit`.

Return *the minimum number of boats to carry every given person*.

[LeetCode Problem Link](https://leetcode.com/problems/boats-to-save-people/)

---

## 1. Approaches Evolution & Greedy Exchange Proof

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Match every remaining heaviest person with the heaviest partner fitting `<= limit` via linear scan. | $O(N^2)$ | $O(N)$ | Repeated partner lookups. |
| **Optimal Greedy** | Sort ascending; pair heaviest (`right`) with lightest (`left`) if `people[left] + people[right] <= limit`. | $O(N \log N)$ | $O(1)$ aux | Proven optimal via exchange argument. |

### Greedy Exchange Argument
- If the heaviest person `people[right]` cannot share a boat with the **lightest** remaining person `people[left]`, they cannot share a boat with anyone else either (`people[right]` must ride solo).
- If `people[left] + people[right] <= limit`, pairing them leaves the lightest remaining candidates larger or equal, never reducing pairing flexibility for anyone lighter than `people[right]`, because each boat only seats 2 people regardless!

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Sort people ascending<br/>left = 0, right = N - 1, boats = 0"] --> B{"left <= right ?"}
    B -- No --> C["Return boats"]
    B -- Yes --> D{"people[left] + people[right] <= limit ?"}
    D -- Yes --> E["Pair left & right: left++"]
    D -- No --> F["Heavy rides solo"]
    E --> G["right--, boats++"]
    F --> G
    G --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N \log N)$ dominated by sorting; pointer pairing runs in $O(N)$.
- **Space Complexity:** $O(1)$ auxiliary variables (ignoring in-place sort stack).
