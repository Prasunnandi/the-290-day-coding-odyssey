"""
LeetCode 1499: Max Value of Equation
Difficulty: Hard
Topic: Sliding Window, Monotonic Queue (Deque), Math

Pattern: Algebraic Term Separation + Monotonic Decreasing Deque
Time Complexity: O(N)
Space Complexity: O(N)
"""

from collections import deque
from typing import List


class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        """
        Maximizes y_i + y_j + |x_i - x_j| for i < j with |x_i - x_j| <= k.
        Because points are sorted ascending by x, x_j - x_i > 0:
          y_i + y_j + (x_j - x_i) = (x_j + y_j) + (y_i - x_i).
        Maintain monotonic decreasing deque of (y_i - x_i) within x_j - x_i <= k.
        """
        dq = deque()  # Stores indices `i` with decreasing (points[i][1] - points[i][0])
        max_val = float("-inf")

        for j, (xj, yj) in enumerate(points):
            # 1. Evict front points beyond window span x_j - x_i > k
            while dq and xj - points[dq[0]][0] > k:
                dq.popleft()

            # 2. Evaluate best prior i at dq[0]
            if dq:
                yi, xi = points[dq[0]][1], points[dq[0]][0]
                cand = (xj + yj) + (yi - xi)
                if cand > max_val:
                    max_val = cand

            # 3. Maintain decreasing (y - x) invariant at back
            curr_diff = yj - xj
            while dq and (points[dq[-1]][1] - points[dq[-1]][0]) <= curr_diff:
                dq.pop()

            dq.append(j)

        return max_val


def main():
    solver = Solution()

    # Test 1: [[1,3],[2,0],[5,10],[6,-10]], k = 1 -> 4
    assert solver.findMaxValueOfEquation([[1, 3], [2, 0], [5, 10], [6, -10]], 1) == 4, "Test 1 Failed"

    # Test 2: [[0,0],[3,0],[9,2]], k = 3 -> 3
    assert solver.findMaxValueOfEquation([[0, 0], [3, 0], [9, 2]], 3) == 3, "Test 2 Failed"

    # Test 3: Negative values
    assert solver.findMaxValueOfEquation([[-19, 9], [-15, -19], [-5, -8], [7, 5]], 10) == -6, "Test 3 Failed"

    print("All tests passed for LeetCode 1499: Max Value of Equation!")


if __name__ == "__main__":
    main()
