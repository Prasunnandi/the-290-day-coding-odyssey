"""
LeetCode 42: Trapping Rain Water
Difficulty: Hard
Topic: Two Pointers, Dynamic Programming, Stack

Pattern: Dual-Elevation Peak Boundary Convergence
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place
"""

from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        """
        Computes total trapped water in O(N) time and O(1) memory
        using dual pointers and running elevation peaks.
        """
        if not height:
            return 0

        left, right = 0, len(height) - 1
        left_max = 0
        right_max = 0
        trapped_water = 0

        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    trapped_water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    trapped_water += right_max - height[right]
                right -= 1

        return trapped_water


def main():
    solver = Solution()

    # Test 1: standard terrain
    assert solver.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6, "Test 1 Failed"

    # Test 2: bowl shape
    assert solver.trap([4, 2, 0, 3, 2, 5]) == 9, "Test 2 Failed"

    # Test 3: flat
    assert solver.trap([1, 1, 1]) == 0, "Test 3 Failed"

    # Test 4: strictly increasing
    assert solver.trap([1, 2, 3, 4, 5]) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 42: Trapping Rain Water!")


if __name__ == "__main__":
    main()
