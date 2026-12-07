"""
LeetCode 1248: Count Number of Nice Subarrays
Difficulty: Medium
Topic: Sliding Window, Math, Prefix Sum

Pattern: AtMost(K) - AtMost(K - 1) Parity Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant memory (beats O(N) Prefix Hash Map)
"""

from typing import List


class Solution:
    def _at_most_odds(self, nums: List[int], k: int) -> int:
        """Counts subarrays containing at most k odd numbers."""
        if k < 0:
            return 0

        left = 0
        odd_count = 0
        subarrays = 0

        for right, num in enumerate(nums):
            odd_count += num & 1

            while odd_count > k:
                odd_count -= nums[left] & 1
                left += 1

            subarrays += right - left + 1

        return subarrays

    def numberOfSubarrays(self, nums: List[int], k: int) -> int:
        """Nice subarrays (exactly k odds) = atMost(k) - atMost(k - 1)."""
        return self._at_most_odds(nums, k) - self._at_most_odds(nums, k - 1)


def main():
    solver = Solution()

    # Test 1: [1,1,2,1,1], k = 3 -> 2
    assert solver.numberOfSubarrays([1, 1, 2, 1, 1], 3) == 2, "Test 1 Failed"

    # Test 2: [2,4,6], k = 1 -> 0
    assert solver.numberOfSubarrays([2, 4, 6], 1) == 0, "Test 2 Failed"

    # Test 3: [2,2,2,1,2,2,1,2,2,2], k = 2 -> 16
    assert solver.numberOfSubarrays([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2) == 16, "Test 3 Failed"

    print("All tests passed for LeetCode 1248: Count Number of Nice Subarrays!")


if __name__ == "__main__":
    main()
