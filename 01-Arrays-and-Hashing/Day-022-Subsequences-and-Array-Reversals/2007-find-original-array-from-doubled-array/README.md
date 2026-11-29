# 2007. Find Original Array From Doubled Array

## Problem Description
An integer array `original` is transformed into a **doubled** array `changed` by appending **twice the value** of every element in `original`, and then shuffling the resulting array.

Given an array `changed`, return `original` if `changed` is a doubled array. If `changed` is not a doubled array, return an empty array.

[LeetCode Problem Link](https://leetcode.com/problems/find-original-array-from-doubled-array/)

---

## 1. Algorithmic Principle: Monotonic Pairing

- If `changed.length` is odd, pairing is impossible $\implies$ return `[]`.
- The **smallest positive value** $x$ in `changed` cannot be the doubled version of any other element in `changed`. It must belong to `original`.
- Therefore, $x$ must pair with $2x$.
- Algorithm:
  1. Build a frequency table of all numbers.
  2. For $0$: must appear an even number of times. Add `count[0] / 2` zeroes to result.
  3. Traverse unique keys in ascending order:
     - For each $x$ with count $> 0$, check if $2x$ has at least that many occurrences.
     - If not, pairing is impossible $\implies$ return `[]`.
     - Otherwise, add $x$ to `original` and subtract its count from `freq[2x]`.

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Check len(changed) % 2 == 0"] -- False --> B["Return empty array []"]
    A -- True --> C["Count frequencies of each number"]
    C --> D{"count[0] % 2 != 0 ?"}
    D -- Yes --> B
    D -- No --> E["Pair 0s, sort remaining positive keys"]
    E --> F["For smallest key x with count > 0"]
    F --> G{"count[2x] >= count[x] ?"}
    G -- No --> B
    G -- Yes --> H["Add count[x] copies of x to original<br/>count[2x] -= count[x]"]
    H --> I{"More keys?"}
    I -- Yes --> F
    I -- No --> J["Return original"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N \log N)$ using sorting, or $O(N + \text{maxVal})$ with a frequency array.
- **Space Complexity:** $O(N)$ to store frequencies and the reconstructed array.
