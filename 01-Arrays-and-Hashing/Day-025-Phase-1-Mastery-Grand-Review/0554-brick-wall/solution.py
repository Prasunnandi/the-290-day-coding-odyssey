"""
LeetCode 554: Brick Wall
Difficulty: Medium
Topic: Arrays & Hash Table

Pattern: Prefix Sum Gap Alignment Hashing
Time Complexity: O(Total Bricks)
Space Complexity: O(W) where W is number of distinct gap positions.
"""

from collections import defaultdict
from typing import List


class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        """
        Calculates the minimum number of bricks cut by a vertical line.
        Maximizes the number of gaps aligned along the cut.
        """
        gap_counts = defaultdict(int)
        total_rows = len(wall)

        for row in wall:
            running_sum = 0
            # Exclude the last brick so we don't count the outer right edge
            for brick in row[:-1]:
                running_sum += brick
                gap_counts[running_sum] += 1

        max_gaps = max(gap_counts.values()) if gap_counts else 0
        return total_rows - max_gaps


def main():
    solver = Solution()

    # Test 1: standard brick wall
    wall1 = [
        [1, 2, 2, 1],
        [3, 1, 2],
        [1, 3, 2],
        [2, 4],
        [3, 1, 2],
        [1, 3, 1, 1]
    ]
    # Max gaps = 4 at position 4. Least bricks = 6 - 4 = 2.
    assert solver.leastBricks(wall1) == 2, "Test 1 Failed"

    # Test 2: single brick per row
    wall2 = [[1], [1], [1]]
    assert solver.leastBricks(wall2) == 3, "Test 2 Failed"

    # Test 3: two bricks per row
    wall3 = [[1, 1], [1, 1]]
    assert solver.leastBricks(wall3) == 0, "Test 3 Failed"

    print("All tests passed for LeetCode 554: Brick Wall!")


if __name__ == "__main__":
    main()
