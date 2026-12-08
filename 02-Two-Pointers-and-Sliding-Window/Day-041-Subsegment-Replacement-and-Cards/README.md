# Day 41: Subsegment Replacement & Card Matching

## 📌 Architectural Overview & Theme
Day 41 combines **inverted outer-frequency windows**, **nearest-collision hash maps**, and **unique-element erasure windows**:
1. **Outer-Character Excess Window (#1234)**: Minimizing the replaced middle substring by requiring all character counts *outside* the window to fall within `n / 4` ($O(N)$ time, $O(1)$ space).
2. **Nearest-Duplicate Distance Hashing (#2260)**: Finding the shortest subarray with a duplicate value directly via a single-pass `last_seen` index map ($O(N)$ time, $O(N)$ space) rather than contracting a window.
3. **Unique-Element Subarray Sum Maximization (#1695)**: Tracking a running sum alongside a uniqueness set to maximize score when removing duplicates ($O(N)$ time, $O(U)$ space).

---

## 🎯 Problems Solved

| LeetCode # | Title | Difficulty | Optimal Time | Optimal Space | Core Architectural Pattern |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **#1234** | Replace the Substring for Balanced String | Medium | $O(N)$ | $O(1)$ | Outer-Frequency Ceiling Sliding Window |
| **#2260** | Minimum Consecutive Cards to Pick Up | Medium | $O(N)$ | $O(N)$ | Nearest-Duplicate Index Hash Map |
| **#1695** | Maximum Erasure Value | Medium | $O(N)$ | $O(U)$ | Uniqueness-Constrained Rolling Sum Window |
