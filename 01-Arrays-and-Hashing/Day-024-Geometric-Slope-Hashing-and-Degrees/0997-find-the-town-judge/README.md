# 0997. Find the Town Judge

## Problem Description
In a town, there are `n` people labeled from `1` to `n`. There is a rumor that one of these people is secretly the town judge.

If the town judge exists, then:
1. The town judge trusts nobody.
2. Everybody (except for the town judge) trusts the town judge.
3. There is exactly one person that satisfies properties 1 and 2.

You are given an array `trust` where `trust[i] = [ai, bi]` representing that the person labeled `ai` trusts the person labeled `bi`.

Return *the label of the town judge if the town judge exists and can be identified, or return* `-1` *otherwise*.

[LeetCode Problem Link](https://leetcode.com/problems/find-the-town-judge/)

---

## 1. Algorithmic Principle: Net Degree Balance Invariant

In graph theory terms:
- A person trusting someone has an **out-degree**.
- A person being trusted has an **in-degree**.
- The town judge must have $\text{out-degree} = 0$ and $\text{in-degree} = n - 1$.
- Combining both into a single **net degree** balance metric:
  $$\text{net\_degree}[p] = \text{in\_degree}[p] - \text{out\_degree}[p]$$
- For the judge:
  $$\text{net\_degree}[\text{judge}] = (n - 1) - 0 = n - 1$$
- For any regular citizen:
  $$\text{net\_degree}[c] \le (n - 2) - 1 < n - 1$$
- Therefore, exactly one person can achieve score $n - 1$.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N + E)$ where $E = \text{len}(trust)$.
- **Space Complexity:** $O(N)$ for the degree array.
