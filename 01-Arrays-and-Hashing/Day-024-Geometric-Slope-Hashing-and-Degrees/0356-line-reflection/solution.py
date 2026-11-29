"""
LeetCode 356: Line Reflection
Difficulty: Medium
Topic: Arrays, Hash Table, Math, Geometry

Pattern: Dual-Coordinate Reflection Set Invariant
Time Complexity: O(N)
Space Complexity: O(N)
"""

from typing import List


class Solution:
    def isReflected(self, points: List[List[int]]) -> bool:
        """
        Determines if there is a line parallel to y-axis reflecting all points.
        1. Find min and max x-coordinates.
        2. Doubled reflection target sum: S = min_x + max_x.
        3. Every (x, y) must have a counterpart (S - x, y).
        """
        if not points:
            return True

        point_set = set()
        min_x = float("inf")
        max_x = float("-inf")

        for x, y in points:
            point_set.add((x, y))
            if x < min_x:
                min_x = x
            if x > max_x:
                max_x = x

        target_sum = min_x + max_x

        for x, y in point_set:
            reflected_x = target_sum - x
            if (reflected_x, y) not in point_set:
                return False

        return True


def main():
    solver = Solution()

    # Test 1: points = [[1,1],[-1,1]] -> symmetric across x = 0 (target_sum = 0)
    assert solver.isReflected([[1, 1], [-1, 1]]) is True, "Test 1 Failed"

    # Test 2: points = [[1,1],[-1,-1]] -> not symmetric across vertical line
    assert solver.isReflected([[1, 1], [-1, -1]]) is False, "Test 2 Failed"

    # Test 3: duplicates
    assert solver.isReflected([[1, 1], [1, 1], [-1, 1]]) is True, "Test 3 Failed"

    # Test 4: single point
    assert solver.isReflected([[0, 0]]) is True, "Test 4 Failed"

    print("All tests passed for LeetCode 356: Line Reflection!")


if __name__ == "__main__":
    main()
