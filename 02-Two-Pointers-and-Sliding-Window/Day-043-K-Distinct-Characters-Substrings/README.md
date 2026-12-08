# Day 43: Longest Substrings with At Most K Distinct / Frequency Constraints

## 📌 Architectural Overview & Theme
Day 43 explores the duality between **per-element frequency ceilings** and **total distinct-cardinality bounds** inside dynamic sliding windows:
1. **Per-Key Frequency Cap (#2958)**: Bounding every element's individual multiplicity inside `[left .. right]` (`freq[x] <= k`), where shrinking is triggered solely by the newly incremented `nums[right]` exceeding `k`.
2. **General At-Most-K Distinct Characters (#340)**: Handling arbitrary Unicode / ASCII alphabets with frequency map eviction (`del map[ch]` when count reaches 0).
3. **Jump-Pointer At-Most-2 Distinct Optimization (#159)**: Replacing slow step-by-step left contraction with $O(1)$ direct jumps past the smallest `last_seen` index whenever a 3rd distinct character enters!

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#2958** | Length of Longest Subarray With at Most K Frequency | Medium | $O(N)$ | $O(N)$ | Single-Element Frequency Cap Sliding Window |
| **#340** | Longest Substring with At Most K Distinct Characters | Medium | $O(N)$ | $O(k)$ | Map-Bounded Distinct-Character Sliding Window |
| **#159** | Longest Substring with At Most Two Distinct Characters | Medium | $O(N)$ | $O(1)$ | Last-Seen Index Direct-Jump Optimization |
