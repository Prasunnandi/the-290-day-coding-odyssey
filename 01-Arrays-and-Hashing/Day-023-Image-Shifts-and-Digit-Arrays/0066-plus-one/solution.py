"""
LeetCode 66: Plus One
Difficulty: Easy
Topic: Arrays & Math

Pattern: In-Place Least-Significant Carry Ripple with Early Exit
Time Complexity: O(N)
Space Complexity: O(1) in-place (O(N) only if all digits are 9)
"""

from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        """
        Increments the integer represented by digits by one.
        Mutates digits in-place, early-terminating on the first non-9 digit.
        """
        n = len(digits)

        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0

        # If loop finishes, all digits were 9 (e.g. 999 -> 1000)
        return [1] + digits


def main():
    solver = Solution()

    # Test 1: standard increment
    assert solver.plusOne([1, 2, 3]) == [1, 2, 4], "Test 1 Failed"

    # Test 2: internal carry
    assert solver.plusOne([4, 3, 2, 1]) == [4, 3, 2, 2], "Test 2 Failed"

    # Test 3: end carry
    assert solver.plusOne([9]) == [1, 0], "Test 3 Failed"

    # Test 4: multi-digit overflow
    assert solver.plusOne([9, 9, 9]) == [1, 0, 0, 0], "Test 4 Failed"

    print("All tests passed for LeetCode 66: Plus One!")


if __name__ == "__main__":
    main()
