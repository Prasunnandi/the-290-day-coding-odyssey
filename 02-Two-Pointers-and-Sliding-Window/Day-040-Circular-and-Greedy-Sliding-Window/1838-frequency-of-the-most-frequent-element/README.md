# 1838. Frequency of the Most Frequent Element

## Problem Description
The **frequency** of an element is the number of times it occurs in an array.

You are given an integer array `nums` and an integer `k`. In one operation, you can choose an index of `nums` and increment the element at that index by `1`.

Return *the **maximum possible frequency** of an element after performing **at most*** `k` *operations*.

[LeetCode Problem Link](https://leetcode.com/problems/frequency-of-the-most-frequent-element/)

---

## 1. Approaches Evolution: Brute Force $\to$ Prefix Binary Search $\to$ Sorted Area Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Try raising preceding elements to every candidate `nums[i]`. | $O(N^2)$ | $O(1)$ | Fails $N = 10^5$. |
| **Sort + Prefix Binary Search** | Compute prefix sums; binary search earliest index `left` satisfying budget. | $O(N \log N)$ | $O(N)$ | Requires extra prefix sum array. |
| **Optimal Sorted Window** | Sort ascending; track `currSum`; shrink `left` while `nums[r]*(r-l+1) - currSum > k`. | $O(N \log N)$ | $O(1)$ aux | Requires **64-bit `long`** in Java since `nums[r] * width` reaches $10^{10}$. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["Sort nums ascending<br/>left = 0, currSum = 0, maxFreq = 0"] --> B["Loop right from 0 to N - 1"]
    B --> C["target = nums[right]<br/>currSum += target"]
    C --> D{"target * (right - left + 1) - currSum > k ?"}
    D -- Yes --> E["currSum -= nums[left]<br/>left++"]
    E --> D
    D -- No --> F["maxFreq = max(maxFreq, right - left + 1)"]
    F --> G{"More elements?"}
    G -- Yes --> B
    G -- No --> H["Return maxFreq"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N \log N)$ for sorting plus $O(N)$ linear two-pointer scan.
- **Space Complexity:** $O(1)$ auxiliary registers (beyond in-place sorting).
