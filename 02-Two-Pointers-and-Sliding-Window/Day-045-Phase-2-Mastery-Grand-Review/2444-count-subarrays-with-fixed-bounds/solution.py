"""
LeetCode 2444: Count Subarrays With Fixed Bounds
Difficulty: Hard
Topic: Sliding Window, Arrays

Pattern: Three-Barrier Position Tracking
Time Complexity: O(N) strictly single pass
Space Complexity: O(1) strictly constant memory
"""

from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], minK: int, maxK: int) -> int:
        """
        Counts subarrays whose minimum equals minK and maximum equals maxK.
        Tracks:
          - bad_idx: most recent index outside [minK, maxK]
          - last_min: most recent index == minK
          - last_max: most recent index == maxK
        Valid start positions ending at `i` are strictly inside (bad_idx, min(last_min, last_max)].
        """
        bad_idx = -1
        last_min = -1
        last_max = -1
        total = 0

        for i, num in enumerate(nums):
            if num < minK or num > maxK:
                bad_idx = i
            if num == minK:
                last_min = i
            if num == maxK:
                last_max = i

            valid_start_limit = min(last_min, last_max)
            if valid_start_limit > bad_idx:
                total += valid_start_limit - bad_idx

        return total


def main():
    solver = Solution()

    # Test 1: [1,3,5,2,7,5], minK=1, maxK=5 -> 2 ([1,3,5], [1,3,5,2])
    assert solver.countSubarrays([1, 3, 5, 2, 7, 5], 1, 5) == 2, "Test 1 Failed"

    # Test 2: [1,1,1,1], minK=1, maxK=1 -> 10 (4 * 5 // 2)
    assert solver.countSubarrays([1, 1, 1, 1], 1, 1) == 10, "Test 2 Failed"

    # Test 3: No valid subarray
    assert solver.countSubarrays([2, 3, 4], 1, 5) == 0, "Test 3 Failed"

    print("All tests passed for LeetCode 2444: Count Subarrays With Fixed Bounds!")


if __name__ == "__main__":
    main()
