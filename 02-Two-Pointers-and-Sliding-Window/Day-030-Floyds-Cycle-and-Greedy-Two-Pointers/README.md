# Day 30: Floyd's Cycle & Greedy Two Pointers

## 📌 Architectural Overview & Theme
Day 30 bridges **implicit state-space cycle detection** with **extremal greedy pairing over sorted arrays**:
1. **Floyd's Tortoise and Hare Cycle Detection (#202)**: Detecting infinite loops in digit-square trajectories using strictly $O(1)$ space instead of a hash set of visited integers.
2. **Greedy Extremal Weight Pairing (#881)**: Minimizing rescue vessels by pairing the heaviest person with the lightest available person under a strict weight limit and 2-person cap.
3. **Largest-First Outer-Edge Convergence (#977)**: Computing sorted squares of an array containing negative values in $O(N)$ linear time by writing largest squared magnitudes from the tail backward.

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#202** | Happy Number | Easy | $O(\log N)$ | $O(1)$ | Floyd's Tortoise & Hare Implicit Cycle Detection |
| **#881** | Boats to Save People | Medium | $O(N \log N)$ | $O(1)$ aux | Sorted Greedy Heavy-Light Extremal Pairing |
| **#977** | Squares of a Sorted Array | Easy | $O(N)$ | $O(N)$ out / $O(1)$ aux | Reverse-Fill Magnitude Comparison Pointers |

---

## 💡 Algorithmic Deep-Dive

### 1. Why Every Happy Number Sequence Terminates or Cycles (#202)
For any $d$-digit number $n \ge 1000$, the maximum sum of squares of its digits is $9^2 \cdot d = 81d$, whereas $n \ge 10^{d-1}$. Since $10^{d-1} > 81d$ for all $d \ge 4$, any large integer rapidly collapses below $243$ ($9^2 \times 3$). Once below $243$, there are at most $243$ distinct states — by the **Pigeonhole Principle**, the trajectory must either hit $1$ or enter a finite cycle (specifically `4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4`).
- Advancing `slow` by 1 step and `fast` by 2 steps narrows their cycle separation by 1 per iteration, guaranteeing collision in $O(1)$ auxiliary memory!
