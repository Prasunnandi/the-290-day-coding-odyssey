"""
LeetCode 334: Increasing Triplet Subsequence
Difficulty: Medium
Topic: Arrays & Greedy

Pattern: Dual-Barrier Greedy State Machine
Time Complexity: O(N)
Space Complexity: O(1) in-place.
"""

from typing import List


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        """
        Determines if there exists i < j < k with nums[i] < nums[j] < nums[k].
        Maintains first and second barrier thresholds.
        """
        first = float("inf")
        second = float("inf")

        for num in nums:
            if num <= first:
                # Smallest element seen so far
                first = num
            elif num <= second:
                # Strictly greater than some previous first, but smaller than current second
                second = num
            else:
                # Strictly greater than second (which already has a valid element before it)
                return True

        return False


def main():
    solver = Solution()

    # Test 1: simple increasing triplet
    assert solver.increasingTriplet([1, 2, 3, 4, 5]) is True, "Test 1 Failed"

    # Test 2: decreasing sequence
    assert solver.increasingTriplet([5, 4, 3, 2, 1]) is False, "Test 2 Failed"

    # Test 3: non-monotonic with valid triplet
    assert solver.increasingTriplet([2, 1, 5, 0, 4, 6]) is True, "Test 3 Failed"

    # Test 4: duplicates
    assert solver.increasingTriplet([1, 1, 1, 1]) is False, "Test 4 Failed"

    print("All tests passed for LeetCode 334: Increasing Triplet Subsequence!")


if __name__ == "__main__":
    main()
