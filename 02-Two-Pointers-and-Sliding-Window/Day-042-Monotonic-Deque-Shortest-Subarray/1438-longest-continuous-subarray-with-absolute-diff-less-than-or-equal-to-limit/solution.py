"""
LeetCode 1438: Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit
Difficulty: Medium
Topic: Sliding Window, Monotonic Queue (Deque)

Pattern: Dual Decreasing-Max & Increasing-Min Deques
Time Complexity: O(N)
Space Complexity: O(N)
"""

from collections import deque
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        """
        Finds the longest subarray where (max - min) <= limit.
        Maintains max_dq (decreasing values) and min_dq (increasing values).
        """
        max_dq = deque()
        min_dq = deque()
        left = 0
        max_len = 0

        for right, num in enumerate(nums):
            while max_dq and nums[max_dq[-1]] < num:
                max_dq.pop()
            max_dq.append(right)

            while min_dq and nums[min_dq[-1]] > num:
                min_dq.pop()
            min_dq.append(right)

            # Contract left while window spread exceeds limit
            while nums[max_dq[0]] - nums[min_dq[0]] > limit:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    assert solver.longestSubarray([8, 2, 4, 7], 4) == 2, "Test 1 Failed"
    assert solver.longestSubarray([10, 1, 2, 4, 7, 2], 5) == 4, "Test 2 Failed"
    assert solver.longestSubarray([4, 2, 2, 2, 4, 4, 2, 2], 0) == 3, "Test 3 Failed"

    print("All tests passed for LeetCode 1438!")


if __name__ == "__main__":
    main()
