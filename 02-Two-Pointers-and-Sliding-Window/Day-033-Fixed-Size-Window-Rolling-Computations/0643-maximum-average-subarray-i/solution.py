"""
LeetCode 643: Maximum Average Subarray I
Difficulty: Easy
Topic: Sliding Window & Arrays

Pattern: Fixed-K Rolling Window Sum
Time Complexity: O(N)
Space Complexity: O(1) strictly constant space
"""

from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        """
        Finds the contiguous subarray of length k with maximum average value.
        Tracks rolling integer sum to eliminate O(N*k) inner loops and float drift.
        """
        window_sum = sum(nums[:k])
        max_sum = window_sum

        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            if window_sum > max_sum:
                max_sum = window_sum

        return max_sum / k


def main():
    solver = Solution()

    # Test 1: Standard mixed positive & negative values -> [12,-5,-6,50] avg 12.75
    res1 = solver.findMaxAverage([1, 12, -5, -6, 50, 3], 4)
    assert abs(res1 - 12.75) < 1e-5, f"Test 1 Failed: {res1}"

    # Test 2: Single element
    res2 = solver.findMaxAverage([5], 1)
    assert abs(res2 - 5.0) < 1e-5, f"Test 2 Failed: {res2}"

    # Test 3: All negative values
    res3 = solver.findMaxAverage([-1, -5, -2, -8], 2)
    assert abs(res3 - (-3.0)) < 1e-5, f"Test 3 Failed: {res3}"

    print("All tests passed for LeetCode 643: Maximum Average Subarray I!")


if __name__ == "__main__":
    main()
