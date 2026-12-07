"""
LeetCode 992: Subarrays with K Different Integers
Difficulty: Hard
Topic: Sliding Window, Hash Table, Counting

Pattern: Inclusion-Exclusion AtMost(K) - AtMost(K - 1)
Time Complexity: O(N) two linear passes
Space Complexity: O(K) bounded frequency dictionary
"""

from collections import defaultdict
from typing import List


class Solution:
    def _at_most_k_distinct(self, nums: List[int], k: int) -> int:
        """Counts contiguous subarrays with at most k distinct integers."""
        if k <= 0:
            return 0

        freq = defaultdict(int)
        left = 0
        count = 0

        for right, num in enumerate(nums):
            freq[num] += 1

            while len(freq) > k:
                left_num = nums[left]
                freq[left_num] -= 1
                if freq[left_num] == 0:
                    del freq[left_num]
                left += 1

            # Every subarray ending at `right` starting from [left .. right] is valid
            count += right - left + 1

        return count

    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        """Exact(K) = AtMost(K) - AtMost(K - 1)."""
        return self._at_most_k_distinct(nums, k) - self._at_most_k_distinct(nums, k - 1)


def main():
    solver = Solution()

    # Test 1: [1,2,1,2,3], k = 2 -> 7
    assert solver.subarraysWithKDistinct([1, 2, 1, 2, 3], 2) == 7, "Test 1 Failed"

    # Test 2: [1,2,1,3,4], k = 3 -> 3
    assert solver.subarraysWithKDistinct([1, 2, 1, 3, 4], 3) == 3, "Test 2 Failed"

    # Test 3: k = 1 -> [1], [1], [1,1], [2], [2], [2,2], [1] -> wait [1,1,2,2,1] with k=1: 3 + 3 + 1 = 7
    assert solver.subarraysWithKDistinct([1, 1, 2, 2, 1], 1) == 7, "Test 3 Failed"

    print("All tests passed for LeetCode 992: Subarrays with K Different Integers!")


if __name__ == "__main__":
    main()
