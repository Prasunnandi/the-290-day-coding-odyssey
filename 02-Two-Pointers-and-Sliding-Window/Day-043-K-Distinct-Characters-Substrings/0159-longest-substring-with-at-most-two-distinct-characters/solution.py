"""
LeetCode 159: Longest Substring with At Most Two Distinct Characters
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Last-Seen Index Direct-Jump Optimization
Time Complexity: O(N) single pass without step-by-step contraction
Space Complexity: O(1) dictionary holds at most 3 keys
"""


class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        """
        Finds longest substring with at most 2 distinct characters.
        Instead of shrinking left one character at a time, jumps `left`
        directly past the character with the earliest last-seen index!
        """
        last_seen = {}
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            last_seen[ch] = right

            if len(last_seen) > 2:
                # Find character whose rightmost index inside window is smallest
                evict_idx = min(last_seen.values())
                del last_seen[s[evict_idx]]
                left = evict_idx + 1

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    assert solver.lengthOfLongestSubstringTwoDistinct("eceba") == 3, "Test 1 Failed"
    assert solver.lengthOfLongestSubstringTwoDistinct("ccaabbb") == 5, "Test 2 Failed"
    assert solver.lengthOfLongestSubstringTwoDistinct("a") == 1, "Test 3 Failed"

    print("All tests passed for LeetCode 159!")


if __name__ == "__main__":
    main()
