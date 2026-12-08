"""
LeetCode 2958: Length of Longest Subarray With at Most K Frequency
Difficulty: Medium
Topic: Sliding Window, Hash Table, Arrays

Pattern: Single-Element Frequency Cap Sliding Window
Time Complexity: O(N)
Space Complexity: O(N)
"""

from collections import defaultdict
from typing import List


class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        """
        Finds the longest subarray where every element occurs at most k times.
        Only the newly added element nums[right] can violate the `<= k` invariant!
        """
        freq = defaultdict(int)
        left = 0
        max_len = 0

        for right, num in enumerate(nums):
            freq[num] += 1

            while freq[num] > k:
                freq[nums[left]] -= 1
                left += 1

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    assert solver.maxSubarrayLength([1, 2, 3, 1, 2, 3, 1, 2], 2) == 6, "Test 1 Failed"
    assert solver.maxSubarrayLength([1, 2, 1, 2, 1, 2, 1, 2], 1) == 2, "Test 2 Failed"
    assert solver.maxSubarrayLength([5, 5, 5, 5, 5, 5, 5], 4) == 4, "Test 3 Failed"

    print("All tests passed for LeetCode 2958!")


if __name__ == "__main__":
    main()
