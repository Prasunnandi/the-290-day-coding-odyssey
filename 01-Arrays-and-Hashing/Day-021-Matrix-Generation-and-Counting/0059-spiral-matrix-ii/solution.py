"""
LeetCode 59: Spiral Matrix II
Difficulty: Medium
Topic: Arrays & Matrix Simulation

Pattern: 4-Boundary Bounding Box Shrink
Time Complexity: O(N^2) - visits each of the N^2 cells exactly once.
Space Complexity: O(1) auxiliary space beyond the output matrix.
"""

from typing import List


class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        """
        Generates an n x n matrix filled with elements from 1 to n^2 in spiral order.
        Uses 4 shrinking boundaries (top, bottom, left, right).
        """
        matrix = [[0] * n for _ in range(n)]
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        val = 1
        max_val = n * n

        while val <= max_val:
            # 1. Traverse from left to right along top boundary
            for col in range(left, right + 1):
                matrix[top][col] = val
                val += 1
            top += 1

            # 2. Traverse from top to bottom along right boundary
            for row in range(top, bottom + 1):
                matrix[row][right] = val
                val += 1
            right -= 1

            # 3. Traverse from right to left along bottom boundary
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    matrix[bottom][col] = val
                    val += 1
                bottom -= 1

            # 4. Traverse from bottom to top along left boundary
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    matrix[row][left] = val
                    val += 1
                left += 1

        return matrix


def main():
    solver = Solution()

    # Test 1: n = 3
    res1 = solver.generateMatrix(3)
    expected1 = [
        [1, 2, 3],
        [8, 9, 4],
        [7, 6, 5]
    ]
    assert res1 == expected1, f"Test 1 Failed: {res1}"

    # Test 2: n = 1
    res2 = solver.generateMatrix(1)
    expected2 = [[1]]
    assert res2 == expected2, f"Test 2 Failed: {res2}"

    # Test 3: n = 4
    res3 = solver.generateMatrix(4)
    assert res3[0] == [1, 2, 3, 4]
    assert res3[1] == [12, 13, 14, 5]
    assert res3[2] == [11, 16, 15, 6]
    assert res3[3] == [10, 9, 8, 7]

    print("All tests passed for LeetCode 59: Spiral Matrix II!")


if __name__ == "__main__":
    main()
