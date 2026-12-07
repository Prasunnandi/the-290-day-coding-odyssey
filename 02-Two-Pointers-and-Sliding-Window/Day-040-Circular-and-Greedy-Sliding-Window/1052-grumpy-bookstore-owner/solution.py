"""
LeetCode 1052: Grumpy Bookstore Owner
Difficulty: Medium
Topic: Sliding Window & Arrays

Pattern: Baseline + Fixed-Width Salvage Window
Time Complexity: O(N) single pass
Space Complexity: O(1) strictly constant space
"""

from typing import List


class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        """
        Sums always-satisfied customers (grumpy[i] == 0) plus the maximum
        number of extra grumpy-minute customers salvaged in a `minutes`-wide window.
        """
        baseline_satisfied = 0
        curr_salvaged = 0
        max_salvaged = 0

        for i in range(len(customers)):
            if grumpy[i] == 0:
                baseline_satisfied += customers[i]
            else:
                curr_salvaged += customers[i]

            if i >= minutes and grumpy[i - minutes] == 1:
                curr_salvaged -= customers[i - minutes]

            if curr_salvaged > max_salvaged:
                max_salvaged = curr_salvaged

        return baseline_satisfied + max_salvaged


def main():
    solver = Solution()

    # Test 1: Standard case -> 10 + 6 = 16
    assert solver.maxSatisfied(
        [1, 0, 1, 2, 1, 1, 7, 5],
        [0, 1, 0, 1, 0, 1, 0, 1],
        3
    ) == 16, "Test 1 Failed"

    # Test 2: Single customer grumpy, minutes = 1 -> 1
    assert solver.maxSatisfied([1], [0], 1) == 1, "Test 2 Failed"

    # Test 3: All grumpy, full cover
    assert solver.maxSatisfied([4, 2, 1], [1, 1, 1], 3) == 7, "Test 3 Failed"

    print("All tests passed for LeetCode 1052: Grumpy Bookstore Owner!")


if __name__ == "__main__":
    main()
