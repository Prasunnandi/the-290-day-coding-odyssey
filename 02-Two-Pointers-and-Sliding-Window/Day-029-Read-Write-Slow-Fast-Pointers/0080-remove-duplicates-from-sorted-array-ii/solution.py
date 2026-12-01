"""
LeetCode 80: Remove Duplicates from Sorted Array II
Difficulty: Medium
Topic: Two Pointers & Arrays

Pattern: Generalized K-Window Write-Lookback Invariant (k = 2)
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        Compacts sorted array in-place so each unique element appears at most twice.
        Uses generalized K-allowance lookback: allow write if write < 2 or nums[read] != nums[write - 2].
        """
        max_allowed = 2
        write = 0

        for num in nums:
            # First k elements always fit; afterward ensure we haven't already written k copies
            if write < max_allowed or num != nums[write - max_allowed]:
                nums[write] = num
                write += 1

        return write


def main():
    solver = Solution()

    # Test 1: Standard case
    nums1 = [1, 1, 1, 2, 2, 3]
    k1 = solver.removeDuplicates(nums1)
    assert k1 == 5 and nums1[:k1] == [1, 1, 2, 2, 3], f"Test 1 Failed: {k1}, {nums1}"

    # Test 2: Longer case with triples and negatives
    nums2 = [0, 0, 1, 1, 1, 1, 2, 3, 3]
    k2 = solver.removeDuplicates(nums2)
    assert k2 == 7 and nums2[:k2] == [0, 0, 1, 1, 2, 3, 3], f"Test 2 Failed: {k2}, {nums2}"

    # Test 3: Length <= 2 edge case
    nums3 = [5, 5]
    k3 = solver.removeDuplicates(nums3)
    assert k3 == 2 and nums3[:k3] == [5, 5], f"Test 3 Failed: {k3}, {nums3}"

    # Test 4: All identical elements
    nums4 = [9, 9, 9, 9, 9]
    k4 = solver.removeDuplicates(nums4)
    assert k4 == 2 and nums4[:k4] == [9, 9], f"Test 4 Failed: {k4}, {nums4}"

    print("All tests passed for LeetCode 80: Remove Duplicates from Sorted Array II!")


if __name__ == "__main__":
    main()
