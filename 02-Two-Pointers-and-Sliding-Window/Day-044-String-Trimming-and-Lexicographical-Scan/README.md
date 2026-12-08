# Day 44: String Trimming & Two-Pointer Lexicographical Scan

## 📌 Architectural Overview & Theme
Day 44 elevates Two-Pointer mastery into **symmetry-driven edge stripping**, **optimal $O(1)$-space lexicographical suffix ranking**, and **multi-stream parallel state pointers**:
1. **Symmetric Run Stripping (#1750)**: Deleting non-empty matching character runs symmetrically from prefix and suffix in $O(N)$ time and $O(1)$ space.
2. **Duval Two-Pointer Suffix Dominance (#1163)**: Discovering the lexicographically maximal substring in $O(N)$ time and $O(1)$ auxiliary memory without building Suffix Arrays or Suffix Trees!
3. **Next-Character Waiting Bucket Pointers (#792)**: Advancing thousands of subsequence pointer states simultaneously in a single pass over `s` ($O(|s| + \sum |w|)$ time).

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#1750** | Minimum Length of String After Deleting Similar Ends | Medium | $O(N)$ | $O(1)$ | Converging Matching-Run Prefix/Suffix Trimming |
| **#1163** | Last Substring in Lexicographical Order | Hard | $O(N)$ | $O(1)$ | Two-Pointer Suffix Dominance Elimination |
| **#792** | Number of Matching Subsequences | Medium | $O(|s| + \sum |w|)$ | $O(W)$ | Multi-Word Next-Character Waiting Buckets |
