"""
LeetCode 11: Container With Most Water
Difficulty: Medium
Topic: Two Pointers & Greedy

Pattern: Greedy Bottleneck Elimination
Time Complexity: O(N)
Space Complexity: O(1) in-place
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        """
        Calculates maximum water container area using two converging pointers.
        Time: O(N)
        Space: O(1)
        """
        left, right = 0, len(height) - 1
        max_water = 0

        while left < right:
            width = right - left
            h_left = height[left]
            h_right = height[right]

            current_area = width * min(h_left, h_right)
            if current_area > max_water:
                max_water = current_area

            # Always advance the shorter wall (the limiting bottleneck)
            if h_left < h_right:
                left += 1
            else:
                right -= 1

        return max_water


def main():
    solver = Solution()

    # Test 1: standard heights
    assert solver.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49, "Test 1 Failed"

    # Test 2: two equal bars
    assert solver.maxArea([1, 1]) == 1, "Test 2 Failed"

    # Test 3: decreasing heights
    assert solver.maxArea([4, 3, 2, 1, 4]) == 16, "Test 3 Failed"

    print("All tests passed for LeetCode 11: Container With Most Water!")


if __name__ == "__main__":
    main()
