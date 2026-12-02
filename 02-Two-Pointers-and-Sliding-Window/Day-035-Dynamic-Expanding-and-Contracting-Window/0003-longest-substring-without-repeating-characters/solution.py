"""
LeetCode 3: Longest Substring Without Repeating Characters
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Jump-Pointer Last-Seen Index Window
Time Complexity: O(N) single pass
Space Complexity: O(min(N, Sigma)) where Sigma is charset size
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Finds length of the longest substring with all unique characters.
        Stores last seen index of each char so `left` jumps directly past collisions.
        """
        last_seen = {}
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            # Only jump `left` if previous occurrence falls inside the active window
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1

            last_seen[ch] = right
            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    # Test 1: "abcabcbb" -> 3 ("abc")
    assert solver.lengthOfLongestSubstring("abcabcbb") == 3, "Test 1 Failed"

    # Test 2: "bbbbb" -> 1 ("b")
    assert solver.lengthOfLongestSubstring("bbbbb") == 1, "Test 2 Failed"

    # Test 3: "pwwkew" -> 3 ("wke")
    assert solver.lengthOfLongestSubstring("pwwkew") == 3, "Test 3 Failed"

    # Test 4: Collision before current `left` ("abba") -> 2 ("ab" or "ba")
    assert solver.lengthOfLongestSubstring("abba") == 2, "Test 4 Failed"

    # Test 5: Empty string
    assert solver.lengthOfLongestSubstring("") == 0, "Test 5 Failed"

    print("All tests passed for LeetCode 3: Longest Substring Without Repeating Characters!")


if __name__ == "__main__":
    main()
