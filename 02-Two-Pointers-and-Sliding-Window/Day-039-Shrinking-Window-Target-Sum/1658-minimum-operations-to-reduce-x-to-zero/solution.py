"""
LeetCode 1658: Minimum Operations to Reduce X to Zero
Difficulty: Medium
Topic: Sliding Window, Prefix Sum, Arrays

Pattern: Complementary Middle Target-Sum Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant memory
"""

from typing import List


class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        """
        Minimizes edge removals summing to x by maximizing the length of
        the remaining contiguous middle subarray summing to (sum(nums) - x).
        """
        total_sum = sum(nums)
        target = total_sum - x
        n = len(nums)

        if target < 0:
            return -1
        if target == 0:
            return n

        left = 0
        curr_sum = 0
        max_middle_len = -1

        for right, num in enumerate(nums):
            curr_sum += num

            while curr_sum > target and left <= right:
                curr_sum -= nums[left]
                left += 1

            if curr_sum == target:
                curr_len = right - left + 1
                if curr_len > max_middle_len:
                    max_middle_len = curr_len

        return -1 if max_middle_len == -1 else (n - max_middle_len)


def main():
    solver = Solution()

    # Test 1: [1,1,4,2,3], x = 5 -> 2 (remove 2 and 3; middle sum = 6, len 3)
    assert solver.minOperations([1, 1, 4, 2, 3], 5) == 2, "Test 1 Failed"

    # Test 2: Impossible [5,6,7,8,9], x = 4 -> -1
    assert solver.minOperations([5, 6, 7, 8, 9], 4) == -1, "Test 2 Failed"

    # Test 3: [3,2,20,1,1,3], x = 10 -> 5
    assert solver.minOperations([3, 2, 20, 1, 1, 3], 10) == 5, "Test 3 Failed"

    # Test 4: Whole array equals x -> n
    assert solver.minOperations([1, 2, 3], 6) == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 1658: Minimum Operations to Reduce X to Zero!")


if __name__ == "__main__":
    main()
