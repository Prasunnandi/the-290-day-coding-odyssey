"""
LeetCode 1493: Longest Subarray of 1's After Deleting One Element
Difficulty: Medium
Topic: Sliding Window, Dynamic Programming, Arrays

Pattern: At-Most-1-Zero Mandatory Deletion Sliding Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant space
"""

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        """
        Finds the longest contiguous subarray of 1s after deleting MUST-1 element.
        Maintains a sliding window containing at most 1 zero (`zeros <= 1`).
        Result span is `right - left` (automatically deducting 1 for mandatory deletion).
        """
        left = 0
        zeros = 0
        max_len = 0

        for right, num in enumerate(nums):
            if num == 0:
                zeros += 1

            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1

            # Because we MUST delete one element, remaining length is (right - left + 1) - 1 = right - left
            curr_len = right - left
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    # Test 1: [1, 1, 0, 1] -> 3
    assert solver.longestSubarray([1, 1, 0, 1]) == 3, "Test 1 Failed"

    # Test 2: [0, 1, 1, 1, 0, 1, 1, 0, 1] -> 5
    assert solver.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5, "Test 2 Failed"

    # Test 3: All ones [1, 1, 1] -> 2 (must delete one element!)
    assert solver.longestSubarray([1, 1, 1]) == 2, "Test 3 Failed"

    # Test 4: All zeroes [0, 0, 0] -> 0
    assert solver.longestSubarray([0, 0, 0]) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 1493: Longest Subarray of 1's After Deleting One Element!")


if __name__ == "__main__":
    main()
