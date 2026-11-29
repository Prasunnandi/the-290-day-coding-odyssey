"""
LeetCode 1351: Count Negative Numbers in a Sorted Matrix
Difficulty: Easy
Topic: Arrays, Matrix & Two Pointers

Pattern: Staircase Monotonic Elimination (O(M + N))
Time Complexity: O(M + N) where M is rows, N is cols.
Space Complexity: O(1) in-place.
"""

from typing import List


class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        """
        Counts negative numbers in an m x n matrix sorted in non-increasing order.
        Starts at bottom-left (row = m - 1, col = 0) and climbs up / steps right.
        """
        m, n = len(grid), len(grid[0])
        row = m - 1
        col = 0
        negative_count = 0

        while row >= 0 and col < n:
            if grid[row][col] < 0:
                # Since columns and rows are non-increasing:
                # All elements from col to n - 1 in this row are negative!
                negative_count += (n - col)
                # Move to the row above
                row -= 1
            else:
                # Current element is >= 0, move right towards smaller values
                col += 1

        return negative_count


def main():
    solver = Solution()

    # Test 1: standard matrix
    grid1 = [
        [4, 3, 2, -1],
        [3, 2, 1, -1],
        [1, 1, -1, -2],
        [-1, -1, -2, -3]
    ]
    # Expected: 8 negatives
    assert solver.countNegatives(grid1) == 8, "Test 1 Failed"

    # Test 2: all positive
    grid2 = [
        [3, 2],
        [1, 0]
    ]
    assert solver.countNegatives(grid2) == 0, "Test 2 Failed"

    # Test 3: all negative
    grid3 = [
        [-1, -2],
        [-3, -4]
    ]
    assert solver.countNegatives(grid3) == 4, "Test 3 Failed"

    print("All tests passed for LeetCode 1351: Count Negative Numbers in a Sorted Matrix!")


if __name__ == "__main__":
    main()
