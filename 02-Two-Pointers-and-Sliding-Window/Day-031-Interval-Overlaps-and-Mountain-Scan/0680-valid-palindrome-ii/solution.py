"""
LeetCode 680: Valid Palindrome II
Difficulty: Easy
Topic: Two Pointers & String

Pattern: Convergent Mismatch Branch Validation (At Most 1 Deletion)
Time Complexity: O(N)
Space Complexity: O(1) strictly in-place
"""


class Solution:
    def _is_palindrome_range(self, s: str, left: int, right: int) -> bool:
        """Verifies exact palindrome symmetry over s[left .. right]."""
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def validPalindrome(self, s: str) -> bool:
        """
        Determines if s can become a palindrome after deleting at most one character.
        Time: O(N), Space: O(1)
        """
        left, right = 0, len(s) - 1

        while left < right:
            if s[left] != s[right]:
                # Must delete either s[left] or s[right]; test both subranges
                return (
                    self._is_palindrome_range(s, left + 1, right)
                    or self._is_palindrome_range(s, left, right - 1)
                )
            left += 1
            right -= 1

        return True


def main():
    solver = Solution()

    # Test 1: Already palindrome
    assert solver.validPalindrome("aba") is True, "Test 1 Failed"

    # Test 2: Delete one char ('c' or 'b')
    assert solver.validPalindrome("abca") is True, "Test 2 Failed"

    # Test 3: Cannot form palindrome with 1 deletion
    assert solver.validPalindrome("abc") is False, "Test 3 Failed"

    # Test 4: Classic tricky branch choice ("ebcbbececabbacecbbcbe") -> deleting right vs left matters!
    assert solver.validPalindrome("aguokepatgbnvfqmgmlcupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupuculmgmqfvnbgtapekouga") is True, "Test 4 Failed"

    print("All tests passed for LeetCode 680: Valid Palindrome II!")


if __name__ == "__main__":
    main()
