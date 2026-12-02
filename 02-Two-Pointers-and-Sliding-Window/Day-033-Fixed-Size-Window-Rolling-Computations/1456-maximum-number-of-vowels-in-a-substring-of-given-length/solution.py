"""
LeetCode 1456: Maximum Number of Vowels in a Substring of Given Length
Difficulty: Medium
Topic: Sliding Window & String

Pattern: Boolean Characteristic Rolling Window + Early Exit
Time Complexity: O(N)
Space Complexity: O(1) strictly constant space
"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        """
        Finds maximum number of vowels in any contiguous substring of length k.
        Short-circuits immediately if a window hits k vowels (theoretical ceiling).
        """
        vowels = {"a", "e", "i", "o", "u"}

        curr_vowels = sum(1 for ch in s[:k] if ch in vowels)
        max_vowels = curr_vowels
        if max_vowels == k:
            return k

        for i in range(k, len(s)):
            if s[i] in vowels:
                curr_vowels += 1
            if s[i - k] in vowels:
                curr_vowels -= 1

            if curr_vowels > max_vowels:
                max_vowels = curr_vowels
                if max_vowels == k:
                    return k

        return max_vowels


def main():
    solver = Solution()

    # Test 1: "abciiidef", k = 3 -> 3 ("iii")
    assert solver.maxVowels("abciiidef", 3) == 3, "Test 1 Failed"

    # Test 2: "aeiou", k = 2 -> 2
    assert solver.maxVowels("aeiou", 2) == 2, "Test 2 Failed"

    # Test 3: "leetcode", k = 3 -> 2 ("lee", "eet", "ode")
    assert solver.maxVowels("leetcode", 3) == 2, "Test 3 Failed"

    # Test 4: No vowels
    assert solver.maxVowels("rhythms", 4) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 1456: Maximum Number of Vowels in a Substring of Given Length!")


if __name__ == "__main__":
    main()
