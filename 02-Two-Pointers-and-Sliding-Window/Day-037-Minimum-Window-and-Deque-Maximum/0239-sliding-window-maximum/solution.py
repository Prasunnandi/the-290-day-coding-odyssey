"""
LeetCode 239: Sliding Window Maximum
Difficulty: Hard
Topic: Sliding Window, Monotonic Queue (Deque)

Pattern: Monotonic Decreasing Index Deque
Time Complexity: O(N) each index enters and leaves deque at most once
Space Complexity: O(k) max indices inside deque
"""

from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        """
        Computes maximum value inside each contiguous k-element sliding window.
        Maintains indices in `dq` such that corresponding values are strictly decreasing.
        """
        dq = deque()
        result = []

        for i, num in enumerate(nums):
            # 1. Evict front index if it fell outside [i - k + 1 .. i]
            if dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Maintain strictly decreasing values: drop dominated back elements
            while dq and nums[dq[-1]] <= num:
                dq.pop()

            # 3. Push current index
            dq.append(i)

            # 4. Emit window max once first full window forms
            if i >= k - 1:
                result.append(nums[dq[0]])

        return result


def main():
    solver = Solution()

    # Test 1: Standard case
    assert solver.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7], "Test 1 Failed"

    # Test 2: Single element
    assert solver.maxSlidingWindow([1], 1) == [1], "Test 2 Failed"

    # Test 3: Strictly decreasing -> deque retains up to k items
    assert solver.maxSlidingWindow([9, 7, 5, 3, 1], 3) == [9, 7, 5], "Test 3 Failed"

    # Test 4: k = 1 -> returns identical array
    assert solver.maxSlidingWindow([4, -2], 1) == [4, -2], "Test 4 Failed"

    print("All tests passed for LeetCode 239: Sliding Window Maximum!")


if __name__ == "__main__":
    main()
