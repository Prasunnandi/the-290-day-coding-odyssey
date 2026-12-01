"""
LeetCode 611: Valid Triangle Number
Difficulty: Medium
Topic: Two Pointers, Geometry, Sorting

Pattern: Largest-Side Anchored Two-Pointer Batch Count
Time Complexity: O(N^2)
Space Complexity: O(1) auxiliary space beyond sort
"""

from typing import List


class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        """
        Counts triplets (i, j, k) forming valid triangles (a + b > c).
        Sorts ascending and anchors the LARGEST side c = nums[k].
        Time: O(N^2), Space: O(1) auxiliary
        """
        nums.sort()
        n = len(nums)
        count = 0

        # Fix largest side k from n - 1 down to 2
        for k in range(n - 1, 1, -1):
            left, right = 0, k - 1
            while left < right:
                if nums[left] + nums[right] > nums[k]:
                    # Since nums is sorted, every index m in [left .. right - 1]
                    # paired with `right` and `k` also satisfies nums[m] + nums[right] > nums[k]
                    count += (right - left)
                    right -= 1
                else:
                    left += 1

        return count


def main():
    solver = Solution()

    # Test 1: [2, 2, 3, 4] -> 3 ([2,3,4], [2,3,4], [2,2,3])
    assert solver.triangleNumber([2, 2, 3, 4]) == 3, "Test 1 Failed"

    # Test 2: [4, 2, 3, 4] -> 4
    assert solver.triangleNumber([4, 2, 3, 4]) == 4, "Test 2 Failed"

    # Test 3: Array with zeros [0, 1, 0, 1] -> 0
    assert solver.triangleNumber([0, 1, 0, 1]) == 0, "Test 3 Failed"

    # Test 4: Too few elements [3, 4] -> 0
    assert solver.triangleNumber([3, 4]) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 611: Valid Triangle Number!")


if __name__ == "__main__":
    main()
