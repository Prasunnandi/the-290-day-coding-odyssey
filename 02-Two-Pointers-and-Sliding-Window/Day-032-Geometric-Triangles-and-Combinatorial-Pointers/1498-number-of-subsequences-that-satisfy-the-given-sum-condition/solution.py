"""
LeetCode 1498: Number of Subsequences That Satisfy the Given Sum Condition
Difficulty: Medium
Topic: Two Pointers, Binary Exponentiation, Sorting

Pattern: Sorted Two-Pointer Window Exponential Accumulation
Time Complexity: O(N log N)
Space Complexity: O(N) precomputed powers of 2 modulo 10^9 + 7
"""

from typing import List


class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:
        """
        Counts non-empty subsequences where min(seq) + max(seq) <= target.
        Since min+max is permutation-invariant, sort nums and count 2^(right - left)
        for each minimal anchor `left` paired with maximal `right`.
        """
        MOD = 10**9 + 7
        n = len(nums)
        nums.sort()

        # Precompute powers of 2 mod (10^9 + 7) in O(N)
        pow2 = [1] * n
        for i in range(1, n):
            pow2[i] = (pow2[i - 1] * 2) % MOD

        left, right = 0, n - 1
        total = 0

        while left <= right:
            if nums[left] + nums[right] <= target:
                # Fix nums[left] inside the subsequence; each of (right - left) remaining elements
                # in nums[left + 1 .. right] may independently be picked or skipped.
                total = (total + pow2[right - left]) % MOD
                left += 1
            else:
                right -= 1

        return total


def main():
    solver = Solution()

    # Test 1: nums = [3,5,6,7], target = 9 -> 4 ([3], [3,5], [3,5,6], [3,6])
    assert solver.numSubseq([3, 5, 6, 7], 9) == 4, "Test 1 Failed"

    # Test 2: nums = [3,3,6,8], target = 10 -> 6
    assert solver.numSubseq([3, 3, 6, 8], 10) == 6, "Test 2 Failed"

    # Test 3: nums = [2,3,3,4,6,7], target = 12 -> 61
    assert solver.numSubseq([2, 3, 3, 4, 6, 7], 12) == 61, "Test 3 Failed"

    # Test 4: No valid subsequence
    assert solver.numSubseq([5, 6, 7], 5) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 1498: Number of Subsequences That Satisfy the Given Sum Condition!")


if __name__ == "__main__":
    main()
