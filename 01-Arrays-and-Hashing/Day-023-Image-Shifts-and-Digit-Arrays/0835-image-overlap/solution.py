"""
LeetCode 835: Image Overlap
Difficulty: Medium
Topic: Arrays & Hash Table

Pattern: Coordinate Difference Vector Frequency Hashing
Time Complexity: O(L1 * L2 + N^2) where L1, L2 are counts of 1s.
Space Complexity: O(L1 + L2)
"""

from collections import defaultdict
from typing import List


class Solution:
    def largestOverlap(self, img1: List[List[int]], img2: List[List[int]]) -> int:
        """
        Finds the largest possible overlap when translating one binary image over another.
        Extracts active 1s coordinates and hashes pairwise translation vectors.
        """
        n = len(img1)
        ones1 = []
        ones2 = []

        # 1. Extract coordinates of 1s in both images
        for r in range(n):
            for c in range(n):
                if img1[r][c] == 1:
                    ones1.append((r, c))
                if img2[r][c] == 1:
                    ones2.append((r, c))

        # If either image has no 1s, overlap is 0
        if not ones1 or not ones2:
            return 0

        # 2. Count displacement vector frequencies
        vector_counts = defaultdict(int)
        max_overlap = 0

        for r1, c1 in ones1:
            for r2, c2 in ones2:
                vec = (r1 - r2, c1 - c2)
                vector_counts[vec] += 1
                if vector_counts[vec] > max_overlap:
                    max_overlap = vector_counts[vec]

        return max_overlap


def main():
    solver = Solution()

    # Test 1: standard 3x3 overlap
    img1 = [
        [1, 1, 0],
        [0, 1, 0],
        [0, 1, 0]
    ]
    img2 = [
        [0, 0, 0],
        [0, 1, 1],
        [0, 0, 1]
    ]
    # Shifting right by 1, down by 1 gives 3 overlapping 1s
    assert solver.largestOverlap(img1, img2) == 3, "Test 1 Failed"

    # Test 2: 1x1 match
    assert solver.largestOverlap([[1]], [[1]]) == 1, "Test 2 Failed"

    # Test 3: no overlap possible
    assert solver.largestOverlap([[0]], [[0]]) == 0, "Test 3 Failed"

    print("All tests passed for LeetCode 835: Image Overlap!")


if __name__ == "__main__":
    main()
