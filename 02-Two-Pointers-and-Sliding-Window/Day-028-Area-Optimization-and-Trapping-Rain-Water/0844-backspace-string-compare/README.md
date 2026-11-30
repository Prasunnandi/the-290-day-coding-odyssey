# 0844. Backspace String Compare

## Problem Description
Given two strings `s` and `t`, return `true` *if they are equal when both are typed into empty text editors*. `'#'` means a backspace character.

Note that after backspacing an empty text, the text will continue empty.

**Follow up:** Can you solve it in $O(N)$ time and $O(1)$ space?

[LeetCode Problem Link](https://leetcode.com/problems/backspace-string-compare/)

---

## 1. Algorithmic Principle: Reverse Two-Pointer Scan

- When reading from left to right, we cannot know if a character survives until we read all subsequent backspaces $\implies$ requires an $O(N)$ stack.
- When reading from **right to left**:
  - If we see `'#'`, increment `skip++`.
  - If we see a non-`'#'` character and `skip > 0`, it is deleted! Decrement `skip--`.
  - If we see a non-`'#'` character and `skip == 0`, it is a **surviving active character**.
- Compare active characters in `s` and `t`.
- If both match, decrement pointers and repeat.
- If one string runs out while the other has characters, return `false`.

---

## 2. Complexity Analysis

- **Time Complexity:** $O(N + M)$ because each character in `s` and `t` is visited once.
- **Space Complexity:** $O(1)$ strictly in-place auxiliary space.
