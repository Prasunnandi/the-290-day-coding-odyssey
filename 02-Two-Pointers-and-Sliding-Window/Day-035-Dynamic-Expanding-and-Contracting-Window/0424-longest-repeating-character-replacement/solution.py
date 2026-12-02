"""
LeetCode 424: Longest Repeating Character Replacement
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Non-Shrinking Monotonic Max-Frequency Window
Time Complexity: O(N)
Space Complexity: O(1) fixed 26-letter alphabet table
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Finds the longest substring transformable into identical characters
        using at most k character replacements.
        Validity condition: (window_len - max_freq) <= k.
        """
        freq = [0] * 26
        base = ord("A")
        left = 0
        max_freq = 0
        max_len = 0

        for right, ch in enumerate(s):
            idx = ord(ch) - base
            freq[idx] += 1
            if freq[idx] > max_freq:
                max_freq = freq[idx]

            # Replacements needed = (right - left + 1) - max_freq.
            # If > k, slide left forward by 1 (non-shrinking window property).
            if (right - left + 1) - max_freq > k:
                freq[ord(s[left]) - base] -= 1
                left += 1

            max_len = right - left + 1

        return max_len


def main():
    solver = Solution()

    # Test 1: "ABAB", k = 2 -> 4
    assert solver.characterReplacement("ABAB", 2) == 4, "Test 1 Failed"

    # Test 2: "AABABBA", k = 1 -> 4
    assert solver.characterReplacement("AABABBA", 1) == 4, "Test 2 Failed"

    # Test 3: k = 0 -> longest contiguous run
    assert solver.characterReplacement("AAABBBCC", 0) == 3, "Test 3 Failed"

    # Test 4: Single character
    assert solver.characterReplacement("Z", 0) == 1, "Test 4 Failed"

    print("All tests passed for LeetCode 424: Longest Repeating Character Replacement!")


if __name__ == "__main__":
    main()
