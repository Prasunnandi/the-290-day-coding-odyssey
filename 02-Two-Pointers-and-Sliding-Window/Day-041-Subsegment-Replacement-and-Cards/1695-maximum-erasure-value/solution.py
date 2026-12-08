"""
LeetCode 1695: Maximum Erasure Value
Difficulty: Medium
Topic: Sliding Window, Hash Table, Arrays

Pattern: Uniqueness-Constrained Rolling Sum Window
Time Complexity: O(N)
Space Complexity: O(U) unique elements in active window
"""

from typing import List


class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        """
        Finds the maximum sum of any contiguous subarray containing all unique elements.
        Maintains a hash set of active elements alongside running window sum.
        """
        seen = set()
        left = 0
        curr_sum = 0
        max_sum = 0

        for num in nums:
            while num in seen:
                left_val = nums[left]
                seen.remove(left_val)
                curr_sum -= left_val
                left += 1

            seen.add(num)
            curr_sum += num
            if curr_sum > max_sum:
                max_sum = curr_sum

        return max_sum


def main():
    solver = Solution()

    assert solver.maximumUniqueSubarray([4, 2, 4, 5, 6]) == 17, "Test 1 Failed"
    assert solver.maximumUniqueSubarray([5, 2, 1, 2, 5, 2, 1, 2, 5]) == 8, "Test 2 Failed"
    assert solver.maximumUniqueSubarray([10]) == 10, "Test 3 Failed"

    print("All tests passed for LeetCode 1695!")


if __name__ == "__main__":
    main()
