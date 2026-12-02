# 1493. Longest Subarray of 1's After Deleting One Element

## Problem Description
Given a binary array `nums`, you should delete **one** element from it.

Return *the size of the longest non-empty subarray containing only `1`'s in the resulting array*. Return `0` if there is no such subarray.

[LeetCode Problem Link](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/)

---

## 1. Approaches Evolution: Streak Merge $\to$ At-Most-1-Zero Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Remove each element `i` individually and scan longest contiguous `1`s. | $O(N^2)$ | $O(1)$ | Quadratic scan. |
| **Adjacent Streak DP** | Store previous `1`-run before each `0` and sum with current `1`-run. | $O(N)$ | $O(1)$ | Requires careful all-ones edge-case handling (`allOnes -> N - 1`). |
| **Optimal Sliding Window** | Allow at most `1` zero inside `[left .. right]`; track `maxLen = max(maxLen, right - left)`. | $O(N)$ | $O(1)$ | Measuring `right - left` automatically deducts 1 for the mandatory deletion, solving `[1, 1, 1] -> 2` seamlessly! |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["left = 0, zeros = 0, maxLen = 0"] --> B["Loop right from 0 to N - 1"]
    B --> C{"nums[right] == 0 ?"}
    C -- Yes --> D["zeros++"]
    C -- No --> E["Keep zeros"]
    D --> F{"zeros > 1 ?"}
    E --> F
    F -- Yes --> G["If nums[left] == 0: zeros--<br/>left++"]
    G --> F
    F -- No --> H["maxLen = max(maxLen, right - left)"]
    H --> I{"More elements?"}
    I -- Yes --> B
    I -- No --> J["Return maxLen"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ linear two-pointer traversal.
- **Space Complexity:** $O(1)$ constant space.
