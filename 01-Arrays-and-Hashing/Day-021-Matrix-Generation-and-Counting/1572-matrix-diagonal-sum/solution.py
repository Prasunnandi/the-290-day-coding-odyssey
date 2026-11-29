"""
LeetCode 1572: Matrix Diagonal Sum
Difficulty: Easy
Topic: Arrays & Matrix Manipulation

Pattern: Single-Pass Symmetric Diagonal Indexing
Time Complexity: O(N) where N is matrix side length.
Space Complexity: O(1) in-place accumulation.
"""

from typing import List


class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        """
        Returns the sum of the matrix diagonals.
        Primary diagonal: mat[i][i]
        Secondary diagonal: mat[i][n - 1 - i]
        Center element is deduplicated when n is odd.
        """
        n = len(mat)
        total_sum = 0

        for i in range(n):
            # Add primary diagonal element
            total_sum += mat[i][i]
            # Add secondary diagonal element
            total_sum += mat[i][n - 1 - i]

        # If n is odd, the exact center element was added twice
        if n % 2 == 1:
            mid = n // 2
            total_sum -= mat[mid][mid]

        return total_sum


def main():
    solver = Solution()

    # Test 1: 3x3 odd matrix
    mat1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    # Primary: 1 + 5 + 9 = 15, Secondary: 3 + 5 + 7 = 15, Center 5 subtracted => 25
    assert solver.diagonalSum(mat1) == 25, "Test 1 Failed"

    # Test 2: 4x4 even matrix
    mat2 = [
        [1, 1, 1, 1],
        [1, 1, 1, 1],
        [1, 1, 1, 1],
        [1, 1, 1, 1]
    ]
    # 4 + 4 = 8
    assert solver.diagonalSum(mat2) == 8, "Test 2 Failed"

    # Test 3: 1x1 matrix
    mat3 = [[5]]
    assert solver.diagonalSum(mat3) == 5, "Test 3 Failed"

    print("All tests passed for LeetCode 1572: Matrix Diagonal Sum!")


if __name__ == "__main__":
    main()
