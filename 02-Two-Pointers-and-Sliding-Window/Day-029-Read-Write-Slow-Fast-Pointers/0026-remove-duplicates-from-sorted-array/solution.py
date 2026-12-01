"""
LeetCode 26: Remove Duplicates from Sorted Array
Difficulty: Easy
Topic: Two Pointers & Arrays

Pattern: Slow/Fast Read-Write Uniqueness Invariant
Time Complexity: O(N) single pass
Space Complexity: O(1) strictly in-place
"""

from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        Compacts sorted array in-place so each unique element appears once.
        Returns k, the count of unique elements in nums[0 .. k - 1].
        """
        if not nums:
            return 0

        # `write` marks the next slot for a newly discovered unique number
        write = 1

        for read in range(1, len(nums)):
            # Compare against the last committed unique element
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1

        return write


def main():
    solver = Solution()

    # Test 1: Standard sorted array with duplicates
    nums1 = [1, 1, 2]
    k1 = solver.removeDuplicates(nums1)
    assert k1 == 2 and nums1[:k1] == [1, 2], f"Test 1 Failed: {k1}, {nums1}"

    # Test 2: Longer array with negative numbers and multiple runs
    nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k2 = solver.removeDuplicates(nums2)
    assert k2 == 5 and nums2[:k2] == [0, 1, 2, 3, 4], f"Test 2 Failed: {k2}, {nums2}"

    # Test 3: Single element
    nums3 = [42]
    k3 = solver.removeDuplicates(nums3)
    assert k3 == 1 and nums3[:k3] == [42], f"Test 3 Failed: {k3}, {nums3}"

    # Test 4: Already strictly increasing
    nums4 = [-3, -1, 0, 5]
    k4 = solver.removeDuplicates(nums4)
    assert k4 == 4 and nums4[:k4] == [-3, -1, 0, 5], f"Test 4 Failed: {k4}, {nums4}"

    print("All tests passed for LeetCode 26: Remove Duplicates from Sorted Array!")


if __name__ == "__main__":
    main()
