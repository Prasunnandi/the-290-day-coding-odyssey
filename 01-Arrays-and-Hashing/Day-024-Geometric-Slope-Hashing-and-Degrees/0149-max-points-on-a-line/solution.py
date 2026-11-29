"""
LeetCode 149: Max Points on a Line
Difficulty: Hard
Topic: Geometry, Math, Hash Table

Pattern: Coprime Rational Slope Vector Hashing
Time Complexity: O(N^2 log(range))
Space Complexity: O(N) auxiliary space per anchor point
"""

from collections import defaultdict
import math
from typing import List


class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        """
        Calculates the maximum number of points that lie on the same straight line.
        Eliminates float precision bugs by hashing coprime reduced (dx, dy) pairs.
        """
        n = len(points)
        if n <= 2:
            return n

        max_collinear = 1

        for i in range(n):
            slopes = defaultdict(int)
            x1, y1 = points[i]

            for j in range(i + 1, n):
                x2, y2 = points[j]
                dx = x2 - x1
                dy = y2 - y1

                # Normalize slope using GCD
                g = math.gcd(abs(dx), abs(dy))
                dx //= g
                dy //= g

                # Canonical orientation: ensure dx > 0 or (dx == 0 and dy > 0)
                if dx < 0 or (dx == 0 and dy < 0):
                    dx = -dx
                    dy = -dy

                slopes[(dx, dy)] += 1

            if slopes:
                current_max = max(slopes.values()) + 1  # +1 includes the anchor point i
                if current_max > max_collinear:
                    max_collinear = current_max

        return max_collinear


def main():
    solver = Solution()

    # Test 1: points = [[1,1],[2,2],[3,3]] -> 3
    assert solver.maxPoints([[1, 1], [2, 2], [3, 3]]) == 3, "Test 1 Failed"

    # Test 2: points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]] -> 4
    pts2 = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
    assert solver.maxPoints(pts2) == 4, "Test 2 Failed"

    # Test 3: 2 points
    assert solver.maxPoints([[0, 0], [1, 1]]) == 2, "Test 3 Failed"

    print("All tests passed for LeetCode 149: Max Points on a Line!")


if __name__ == "__main__":
    main()
