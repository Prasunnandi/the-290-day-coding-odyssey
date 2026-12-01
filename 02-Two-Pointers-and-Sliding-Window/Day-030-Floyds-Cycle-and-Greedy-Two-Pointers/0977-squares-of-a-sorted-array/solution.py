"""
LeetCode 977: Squares of a Sorted Array
Difficulty: Easy
Topic: Two Pointers & Arrays

Pattern: Reverse-Fill Magnitude Comparison Pointers
Time Complexity: O(N)
Space Complexity: O(N) output array (O(1) extra work space)
"""

from typing import List


class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        """
        Squares each element in non-decreasing array `nums` and returns them sorted.
        Because negatives squared turn positive, largest magnitudes lie at ends.
        Time: O(N), Space: O(N) output
        """
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        write = n - 1

        while left <= right:
            left_sq = nums[left] * nums[left]
            right_sq = nums[right] * nums[right]

            if left_sq > right_sq:
                result[write] = left_sq
                left += 1
            else:
                result[write] = right_sq
                right -= 1
            write -= 1

        return result


def main():
    solver = Solution()

    # Test 1: Mixed negative and positive
    assert solver.sortedSquares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100], "Test 1 Failed"

    # Test 2: Heavy negative left side
    assert solver.sortedSquares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121], "Test 2 Failed"

    # Test 3: All negative
    assert solver.sortedSquares([-5, -3, -1]) == [1, 9, 25], "Test 3 Failed"

    # Test 4: Single element
    assert solver.sortedSquares([0]) == [0], "Test 4 Failed"

    print("All tests passed for LeetCode 977: Squares of a Sorted Array!")


if __name__ == "__main__":
    main()
