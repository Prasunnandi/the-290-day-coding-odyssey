"""
LeetCode 125: Valid Palindrome
Difficulty: Easy
Topic: Two Pointers & String

Pattern: Dual-Pointer Inward Filtered Convergence
Time Complexity: O(N)
Space Complexity: O(1) in-place
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Validates if s is a palindrome, considering only alphanumeric
        characters and ignoring case, in O(1) space.
        """
        left, right = 0, len(s) - 1

        while left < right:
            # Skip non-alphanumeric characters on left
            while left < right and not s[left].isalnum():
                left += 1

            # Skip non-alphanumeric characters on right
            while left < right and not s[right].isalnum():
                right -= 1

            # Compare characters case-insensitively
            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True


def main():
    solver = Solution()

    # Test 1: standard palindrome with punctuation
    assert solver.isPalindrome("A man, a plan, a canal: Panama") is True, "Test 1 Failed"

    # Test 2: non-palindrome
    assert solver.isPalindrome("race a car") is False, "Test 2 Failed"

    # Test 3: empty/whitespace string
    assert solver.isPalindrome("   ") is True, "Test 3 Failed"

    # Test 4: numbers
    assert solver.isPalindrome("0P") is False, "Test 4 Failed"

    print("All tests passed for LeetCode 125: Valid Palindrome!")


if __name__ == "__main__":
    main()
