# 0202. Happy Number

## Problem Description
Write an algorithm to determine if a number `n` is happy.

A **happy number** is a number defined by the following process:
- Starting with any positive integer, replace the number by the sum of the squares of its digits.
- Repeat the process until the number equals `1` (where it will stay), or it **loops endlessly in a cycle** which does not include `1`.
- Those numbers for which this process ends in `1` are happy.

[LeetCode Problem Link](https://leetcode.com/problems/happy-number/)

---

## 1. Approaches Evolution: Hash Set $\to$ Floyd's $O(1)$ Cycle Detection

| Approach | Mechanism | Time | Space | Tradeoff |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force / Hardcoded** | Track loop manually or hardcode cycle base 4. | $O(\log N)$ | $O(1)$ | Fragile; doesn't generalize mathematically. |
| **Hash Set Tracking** | Insert each step into `seen` set until `1` or repeat. | $O(\log N)$ | $O(\log N)$ | Allocates dynamic hash structure. |
| **Optimal (Floyd's Cycle)** | Advance `slow` 1 step and `fast` 2 steps per iteration. | $O(\log N)$ | $O(1)$ | Pure register memory; zero allocations. |

---

## 2. Visual State Diagram

```mermaid
stateDiagram-v2
    [*] --> Track: slow = n, fast = next(n)
    Track --> Track: fast != 1 and slow != fast<br/>slow = next(slow), fast = next(next(fast))
    Track --> Happy: fast == 1
    Track --> Cycle: slow == fast (fast != 1)
    Happy --> [*]: Return True
    Cycle --> [*]: Return False
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(\log N)$ to extract digits per step; number collapses below $243$ in at most $O(\log \log N)$ transitions, then resolves within bounded constant iterations.
- **Space Complexity:** $O(1)$ strictly constant auxiliary space.
