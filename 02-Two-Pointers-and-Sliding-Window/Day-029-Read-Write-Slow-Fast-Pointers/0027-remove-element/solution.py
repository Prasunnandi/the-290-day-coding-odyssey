"""
LeetCode 27: Remove Element
Difficulty: Easy
Topic: Two Pointers & Arrays

Pattern: Slow/Fast Read-Write Filtering (+ Opposite-Ends Sparse Swap)
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place
"""

from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        """
        Removes all occurrences of `val` in nums in-place.
        Uses opposite-ends swap compaction when elements to remove are rare,
        minimizing total array writes (note: relative order may change as allowed).
        """
        left = 0
        right = len(nums)

        while left < right:
            if nums[left] == val:
                # Replace with last unexplored element and shrink active boundary
                nums[left] = nums[right - 1]
                right -= 1
            else:
                left += 1

        return right

    def removeElementStable(self, nums: List[int], val: int) -> int:
        """
        Alternative Slow/Fast Read-Write approach that preserves relative ordering.
        Time: O(N), Space: O(1)
        """
        write = 0
        for read in range(len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1
        return write


def main():
    solver = Solution()

    # Test 1: Standard removal
    nums1 = [3, 2, 2, 3]
    k1 = solver.removeElement(nums1, 3)
    assert k1 == 2 and sorted(nums1[:k1]) == [2, 2], f"Test 1 Failed: {k1}, {nums1}"

    # Test 2: Larger array
    nums2 = [0, 1, 2, 2, 3, 0, 4, 2]
    k2 = solver.removeElement(nums2, 2)
    assert k2 == 5 and sorted(nums2[:k2]) == [0, 0, 1, 3, 4], f"Test 2 Failed: {k2}, {nums2}"

    # Test 3: All elements match val
    nums3 = [7, 7, 7]
    k3 = solver.removeElement(nums3, 7)
    assert k3 == 0, f"Test 3 Failed: {k3}"

    # Test 4: Verify stable variant preserves order
    nums4 = [0, 1, 2, 2, 3, 0, 4, 2]
    k4 = solver.removeElementStable(nums4, 2)
    assert k4 == 5 and nums4[:k4] == [0, 1, 3, 0, 4], f"Test 4 Failed: {k4}, {nums4}"

    print("All tests passed for LeetCode 27: Remove Element!")


if __name__ == "__main__":
    main()
