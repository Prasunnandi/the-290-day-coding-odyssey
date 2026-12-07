"""
LeetCode 930: Binary Subarrays With Sum
Difficulty: Medium
Topic: Sliding Window, Prefix Sum, Arrays

Pattern: AtMost(goal) - AtMost(goal - 1) Binary Sum Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant memory (eliminates O(N) prefix hash map)
"""

from typing import List


class Solution:
    def _at_most_sum(self, nums: List[int], target: int) -> int:
        """Counts contiguous subarrays whose sum is <= target."""
        # Crucial guard: when goal == 0, calling atMost(-1) must return 0 safely!
        if target < 0:
            return 0

        left = 0
        curr_sum = 0
        subarrays = 0

        for right, num in enumerate(nums):
            curr_sum += num

            while curr_sum > target:
                curr_sum -= nums[left]
                left += 1

            subarrays += right - left + 1

        return subarrays

    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        """Exact(goal) = AtMost(goal) - AtMost(goal - 1)."""
        return self._at_most_sum(nums, goal) - self._at_most_sum(nums, goal - 1)


def main():
    solver = Solution()

    # Test 1: [1,0,1,0,1], goal = 2 -> 4
    assert solver.numSubarraysWithSum([1, 0, 1, 0, 1], 2) == 4, "Test 1 Failed"

    # Test 2: All zeroes, goal = 0 -> 15 (5 * 6 // 2)
    assert solver.numSubarraysWithSum([0, 0, 0, 0, 0], 0) == 15, "Test 2 Failed"

    # Test 3: Goal = 0 with mixed 1s
    assert solver.numSubarraysWithSum([1, 0, 0, 1, 0], 0) == 4, "Test 3 Failed"

    print("All tests passed for LeetCode 930: Binary Subarrays With Sum!")


if __name__ == "__main__":
    main()
