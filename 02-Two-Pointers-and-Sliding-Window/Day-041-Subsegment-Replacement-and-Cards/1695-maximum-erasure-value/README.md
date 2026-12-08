# 1695. Maximum Erasure Value

## Problem Description
You are given an array of positive integers `nums` and want to erase a subarray containing **unique elements**. The **score** you get by erasing the subarray is equal to the **sum** of its elements.

Return *the **maximum score** you can get by erasing **exactly one** subarray*.

[LeetCode Problem Link](https://leetcode.com/problems/maximum-erasure-value/)

---

## 1. Approaches Evolution: Brute Force $\to$ Uniqueness Sliding Window

| Approach | Strategy | Time | Space | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Brute Force** | Scan unique prefixes starting at each index. | $O(N^2)$ | $O(U)$ | Quadratic runtime. |
| **Optimal Sliding Window** | Maintain `seen` set and `currSum`; shrink `left` while duplicate `num` exists in `seen`. | $O(N)$ | $O(U)$ | Each element enters and leaves `seen` at most once. |

---

## 2. Mermaid Decision Flow

```mermaid
flowchart TD
    A["seen = {}, left = 0, currSum = 0, maxSum = 0"] --> B["Loop num over nums"]
    B --> C{"num in seen ?"}
    C -- Yes --> D["Remove nums[left] from seen<br/>currSum -= nums[left], left++"]
    D --> C
    C -- No --> E["seen.add(num)<br/>currSum += num<br/>maxSum = max(maxSum, currSum)"]
    E --> F{"More items?"}
    F -- Yes --> B
    F -- No --> G["Return maxSum"]
```

---

## 3. Complexity Analysis

- **Time Complexity:** $O(N)$ amortized linear pass.
- **Space Complexity:** $O(U)$ where $U$ is unique elements.
