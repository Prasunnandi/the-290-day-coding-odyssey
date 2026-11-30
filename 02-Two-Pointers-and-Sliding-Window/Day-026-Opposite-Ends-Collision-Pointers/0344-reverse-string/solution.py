"""
LeetCode 344: Reverse String
Difficulty: Easy
Topic: Two Pointers & String

Pattern: In-Place Symmetrical Element Swapping
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place
"""

from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Reverses a list of characters in-place using two converging pointers.
        """
        left, right = 0, len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


def main():
    solver = Solution()

    # Test 1: odd length
    s1 = ["h", "e", "l", "l", "o"]
    solver.reverseString(s1)
    assert s1 == ["o", "l", "l", "e", "h"], f"Test 1 Failed: {s1}"

    # Test 2: even length
    s2 = ["H", "a", "n", "n", "a", "h"]
    solver.reverseString(s2)
    assert s2 == ["h", "a", "n", "n", "a", "H"], f"Test 2 Failed: {s2}"

    # Test 3: single character
    s3 = ["a"]
    solver.reverseString(s3)
    assert s3 == ["a"], f"Test 3 Failed: {s3}"

    print("All tests passed for LeetCode 344: Reverse String!")


if __name__ == "__main__":
    main()
