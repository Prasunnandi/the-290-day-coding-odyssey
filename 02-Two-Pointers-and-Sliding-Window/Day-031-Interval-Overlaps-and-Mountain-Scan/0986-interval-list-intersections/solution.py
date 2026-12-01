"""
LeetCode 986: Interval List Intersections
Difficulty: Medium
Topic: Two Pointers & Intervals

Pattern: Lockstep Earliest-Endpoint Pointer Elimination
Time Complexity: O(M + N)
Space Complexity: O(1) auxiliary space beyond output list
"""

from typing import List


class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        """
        Computes the closed-interval intersection of two sorted, pairwise-disjoint interval lists.
        Time: O(M + N), Space: O(1) auxiliary
        """
        i, j = 0, 0
        m, n = len(firstList), len(secondList)
        intersections = []

        while i < m and j < n:
            start_a, end_a = firstList[i]
            start_b, end_b = secondList[j]

            # Overlap candidate boundaries
            lo = max(start_a, start_b)
            hi = min(end_a, end_b)

            if lo <= hi:
                intersections.append([lo, hi])

            # Advance the pointer whose interval finishes earlier
            if end_a < end_b:
                i += 1
            else:
                j += 1

        return intersections


def main():
    solver = Solution()

    # Test 1: Standard two lists with point intersections [5, 5], [15, 15], [24, 24]
    a1 = [[0, 2], [5, 10], [13, 23], [24, 25]]
    b1 = [[1, 5], [8, 12], [15, 24], [25, 26]]
    exp1 = [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    assert solver.intervalIntersection(a1, b1) == exp1, f"Test 1 Failed: {solver.intervalIntersection(a1, b1)}"

    # Test 2: Empty second list
    assert solver.intervalIntersection([[1, 3], [5, 9]], []) == [], "Test 2 Failed"

    # Test 3: Identical intervals
    assert solver.intervalIntersection([[1, 7]], [[1, 7]]) == [[1, 7]], "Test 3 Failed"

    print("All tests passed for LeetCode 986: Interval List Intersections!")


if __name__ == "__main__":
    main()
