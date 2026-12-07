# 0030. Substring with Concatenation of All Words

## Problem Description
You are given a string `s` and an array of strings `words`. All the strings of `words` are of **the same length**.

A **concatenated string** is a string that exactly contains all the strings of any permutation of `words` concatenated.

Return *an array of the starting indices of all the concatenated substrings in* `s`. You can return the answer in **any order**.

[LeetCode Problem Link](https://leetcode.com/problems/substring-with-concatenation-of-all-words/)

---

## 1. Approaches Evolution: Per-Index Slicing $\to$ Word-Stride Multi-Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | At each start `0 .. N - totalLen`, split into `M` chunks and build fresh map. | $O(N \cdot M \cdot L)$ | $O(M \cdot L)$ | Re-parses overlapping words from scratch at every character. |
| **Optimal Modulo Windows** | Run `L = wordLen` sliding windows stepping by `L`; share work across each offset class. | $O(N \cdot L)$ / $O(N)$ chunks | $O(M \cdot L)$ | Every chunk sliced at most once per pointer; invalid words trigger instant hard reset. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Loop offset from 0 to wordLen - 1"] --> B["left = offset, matched = 0, curr = {}"]
    B --> C["Step right by wordLen across s"]
    C --> D{"word in targetCounts ?"}
    D -- No --> E["curr.clear(), matched = 0<br/>left = right + wordLen"]
    D -- Yes --> F["curr[word]++, matched++"]
    F --> G{"curr[word] > targetCounts[word] ?"}
    G -- Yes --> H["Pop leftWord: curr[leftWord]--<br/>matched--, left += wordLen"]
    H --> G
    G -- No --> I{"matched == numWords ?"}
    I -- Yes --> J["Record start index left"]
    I -- No --> K["Next word step"]
    E --> K
    J --> K
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ word-slice operations total across all `wordLen` modulo offsets ($O(N \cdot L)$ factoring string slicing).
- **Space Complexity:** $O(M \cdot L)$ to store word count hash maps where $M$ is `len(words)`.
