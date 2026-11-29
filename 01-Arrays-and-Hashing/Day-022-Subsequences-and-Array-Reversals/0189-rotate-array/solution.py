"""
LeetCode 189: Rotate Array
Difficulty: Medium
Topic: Arrays & Two Pointers

Pattern: Three-Way In-Place Reversal Algorithm
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place.
"""

from typing import List


class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Rotates nums to the right by k steps in-place.
        Algorithm:
        1. Reverse the entire array [0 ... n - 1]
        2. Reverse first k elements [0 ... k - 1]
        3. Reverse remaining n - k elements [k ... n - 1]
        """
        n = len(nums)
        k = k % n
        if k == 0:
            return

        def reverse(start: int, end: int) -> None:
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1

        # 1. Reverse entire array
        reverse(0, n - 1)
        # 2. Reverse first k elements
        reverse(0, k - 1)
        # 3. Reverse remaining elements
        reverse(k, n - 1)


def main():
    solver = Solution()

    # Test 1: standard rotation
    nums1 = [1, 2, 3, 4, 5, 6, 7]
    solver.rotate(nums1, 3)
    assert nums1 == [5, 6, 7, 1, 2, 3, 4], f"Test 1 Failed: {nums1}"

    # Test 2: k > len(nums)
    nums2 = [-1, -100, 3, 99]
    solver.rotate(nums2, 2)
    assert nums2 == [3, 99, -1, -100], f"Test 2 Failed: {nums2}"

    # Test 3: k == len(nums)
    nums3 = [1, 2]
    solver.rotate(nums3, 2)
    assert nums3 == [1, 2], f"Test 3 Failed: {nums3}"

    print("All tests passed for LeetCode 189: Rotate Array!")


if __name__ == "__main__":
    main()
