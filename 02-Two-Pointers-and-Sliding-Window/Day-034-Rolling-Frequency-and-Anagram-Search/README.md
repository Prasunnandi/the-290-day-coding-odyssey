# Day 34: Rolling Frequency Window & Anagram Search

## 📌 Architectural Overview & Theme
When matching fixed-length **permutations**, **anagrams**, or **DNA motifs** across long strings, comparing full histograms or slicing substrings at every shift introduces unnecessary $O(\Sigma)$ or $O(L)$ inner loops.

Today introduces two $O(1)$-transition fixed-window compression techniques:
1. **Differential `matches` Counter over 26-Slot Histograms (#567 & #438)**: Eliminating the 26-element array comparison inside the loop by tracking how many alphabet letters currently match their target frequency (`matches == 26`).
2. **2-Bit Base-4 Rolling Bitmask / Rabin-Karp Hashing (#187)**: Packing a 10-nucleotide DNA sequence (`A, C, G, T`) into a single 20-bit integer so every character shift advances in $O(1)$ bit-masking time (`((hash << 2) | code) & ((1 << 20) - 1)`).

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#567** | Permutation in String | Medium | $O(|s_1| + |s_2|)$ | $O(1)$ | Fixed Window + $O(1)$ Alphabet Match Counter |
| **#438** | Find All Anagrams in a String | Medium | $O(|s| + |p|)$ | $O(1)$ aux | Fixed Window + Exact Match Index Harvesting |
| **#187** | Repeated DNA Sequences | Medium | $O(N)$ | $O(N)$ | 2-Bit Rolling Integer Bitmask Hashing |

---

## 💡 $O(1)$ Rolling Histogram vs. $O(26 \cdot N)$ Comparison

```mermaid
flowchart LR
    A["Add incoming char r<br/>win[r]++"] --> B{"win[r] == target[r] ?"}
    B -- Yes --> C["matches++"]
    B -- "win[r] == target[r] + 1" --> D["matches--"]
    E["Remove outgoing char l<br/>win[l]--"] --> F{"win[l] == target[l] ?"}
    F -- Yes --> G["matches++"]
    F -- "win[l] == target[l] - 1" --> H["matches--"]
```
Only two alphabet indices (`r` and `l`) change per slide; checking alignment exclusively at those two slots makes every step truly $O(1)$ regardless of alphabet size $\Sigma$.
