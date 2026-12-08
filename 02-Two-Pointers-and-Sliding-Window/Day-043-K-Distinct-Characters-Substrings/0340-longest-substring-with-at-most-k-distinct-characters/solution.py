"""
LeetCode 340: Longest Substring with At Most K Distinct Characters
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Map-Bounded Distinct-Character Sliding Window
Time Complexity: O(N)
Space Complexity: O(k) map never holds more than k + 1 keys
"""

from collections import defaultdict


class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        """
        Finds the length of the longest substring with at most k distinct characters.
        Handles k == 0 safely in O(1).
        """
        if k == 0 or not s:
            return 0

        freq = defaultdict(int)
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            freq[ch] += 1

            while len(freq) > k:
                left_ch = s[left]
                freq[left_ch] -= 1
                if freq[left_ch] == 0:
                    del freq[left_ch]
                left += 1

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    assert solver.lengthOfLongestSubstringKDistinct("eceba", 2) == 3, "Test 1 Failed"
    assert solver.lengthOfLongestSubstringKDistinct("aa", 1) == 2, "Test 2 Failed"
    assert solver.lengthOfLongestSubstringKDistinct("aabbcc", 0) == 0, "Test 3 Failed"

    print("All tests passed for LeetCode 340!")


if __name__ == "__main__":
    main()
