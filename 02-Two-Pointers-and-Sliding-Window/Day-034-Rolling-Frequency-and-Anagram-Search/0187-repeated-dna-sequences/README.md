# 0187. Repeated DNA Sequences

## Problem Description
The **DNA sequence** is composed of a series of nucleotides abbreviated as `'A'`, `'C'`, `'G'`, and `'T'`.

Given a string `s` that represents a DNA sequence, return all the **10-letter-long** sequences (substrings) that occur more than once in a DNA molecule. You may return the answer in **any order**.

[LeetCode Problem Link](https://leetcode.com/problems/repeated-dna-sequences/)

---

## 1. Approaches Evolution: Substring Slicing $\to$ 2-Bit Rolling Integer Bitmask

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Naive String Set** | Slice `s[i : i+10]` at every index and insert string copies into `seen`. | $O(10 \cdot N)$ | $O(10 \cdot N)$ | Allocates $N$ heap strings; hashes all 10 chars repeatedly. |
| **Optimal 2-Bit Bitmask** | Map `A=00, C=01, G=10, T=11`; pack 10 letters into a lossless 20-bit `int`. | $O(N)$ | $O(N)$ | **Collision-free** rolling hash; only slices strings for actual duplicate matches. |

---

## 2. Bitwise Encoding Visual Flow

```mermaid
flowchart TD
    A["Init MASK = (1 << 20) - 1, rollingHash = 0"] --> B["Loop i, char in s"]
    B --> C["rollingHash = ((rollingHash << 2) | code(char)) & MASK"]
    C --> D{"i >= 9 ?"}
    D -- No --> B
    D -- Yes --> E{"rollingHash in seen ?"}
    E -- No --> F["Add rollingHash to seen"]
    E -- Yes --> G{"rollingHash already added ?"}
    G -- No --> H["Append s[i - 9 : i + 1]<br/>Mark added"]
    G -- Yes --> I["Skip duplicate output"]
    F --> B
    H --> B
    I --> B
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ because bitmask updates and integer set lookups run in $O(1)$ per character.
- **Space Complexity:** $O(N)$ storing compact 32-bit integers instead of 10-character strings.
