# Day 38: Exact-K Trick — `AtMost(K) - AtMost(K - 1)`

## 📌 Architectural Overview & Theme
Why does a naive two-pointer window fail when asked to count subarrays with **exact** constraint $K$ (e.g., *exactly* $K$ distinct numbers, *exactly* $K$ odds, or sum *exactly* equal to $K$)?
Because **exact equality lacks monotonicity**: advancing `right` might keep the metric equal to $K$ (e.g., encountering an even number or a zero or an already-seen distinct integer), leaving multiple valid `left` endpoints before `right` with no greedy criterion for where `left` belongs.

The **Inclusion-Exclusion Reduction** solves this cleanly in $O(N)$ time:
$$\text{Exact}(K) = \text{AtMost}(K) - \text{AtMost}(K - 1)$$
Why does `AtMost(K)` restore monotonicity?
Whenever window `[left .. right]` has metric $\le K$, **every** suffix `[m .. right]` for `left <= m <= right` automatically has metric $\le K$ as well! Thus each step simply accumulates `(right - left + 1)` subarrays in $O(1)$ without auxiliary prefix-sum hash maps!

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#992** | Subarrays with K Different Integers | Hard | $O(N)$ | $O(K)$ | `AtMost(K) - AtMost(K - 1)` Distinct Elements |
| **#1248** | Count Number of Nice Subarrays | Medium | $O(N)$ | $O(1)$ | `AtMost(K) - AtMost(K - 1)` Parity Odds |
| **#930** | Binary Subarrays With Sum | Medium | $O(N)$ | $O(1)$ | `AtMost(goal) - AtMost(goal - 1)` Binary Window |

---

## 💡 Set-Theoretic Inclusion-Exclusion Diagram

```mermaid
flowchart LR
    A["All Subarrays with Metric <= K<br/>Count: AtMost(K)"] --> Diff["Subtract:<br/>AtMost(K) - AtMost(K - 1)"]
    B["All Subarrays with Metric <= K - 1<br/>Count: AtMost(K - 1)"] --> Diff
    Diff --> Exact["Subarrays with Metric == K<br/>Count: Exact(K)"]
```
Notice how on `#1248` and `#930`, transforming the problem from Prefix-Sum Hashing to `AtMost(K) - AtMost(K - 1)` cuts memory complexity from **$O(N)$ down to strictly $O(1)$**!
