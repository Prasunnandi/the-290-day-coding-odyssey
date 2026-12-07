"""
LeetCode 1838: Frequency of the Most Frequent Element
Difficulty: Medium
Topic: Sliding Window, Sorting, Greedy

Pattern: Sorted Target-Area Budget Sliding Window
Time Complexity: O(N log N) dominated by sort; linear O(N) post-sort sweep
Space Complexity: O(1) auxiliary space beyond sorting
"""

from typing import List


class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        """
        Finds maximum achievable frequency of any element after incrementing
        elements at most k total times.
        Sort ascending; cost to raise nums[left .. right] to nums[right] is:
        nums[right] * (right - left + 1) - curr_sum.
        """
        nums.sort()
        left = 0
        curr_sum = 0
        max_freq = 0

        for right, target in enumerate(nums):
            curr_sum += target

            while target * (right - left + 1) - curr_sum > k:
                curr_sum -= nums[left]
                left += 1

            curr_len = right - left + 1
            if curr_len > max_freq:
                max_freq = curr_len

        return max_freq


def main():
    solver = Solution()

    # Test 1: [1, 2, 4], k = 5 -> 3 (raise 1, 2 to 4: +3 +2 = 5)
    assert solver.maxFrequency([1, 2, 4], 5) == 3, "Test 1 Failed"

    # Test 2: [1, 4, 8, 13], k = 5 -> 2
    assert solver.maxFrequency([1, 4, 8, 13], 5) == 2, "Test 2 Failed"

    # Test 3: [3, 9, 6], k = 2 -> 1
    assert solver.maxFrequency([3, 9, 6], 2) == 1, "Test 3 Failed"

    print("All tests passed for LeetCode 1838: Frequency of the Most Frequent Element!")


if __name__ == "__main__":
    main()
