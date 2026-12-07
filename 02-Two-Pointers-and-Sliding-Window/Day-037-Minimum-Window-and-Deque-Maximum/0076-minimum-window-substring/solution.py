"""
LeetCode 76: Minimum Window Substring
Difficulty: Hard
Topic: Sliding Window, Hash Table, String

Pattern: Frequency Satisfaction & Greedy Left Contraction
Time Complexity: O(|s| + |t|)
Space Complexity: O(|Sigma|) charset frequency maps
"""

from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        """
        Finds the minimum-length substring of s containing every character
        (with multiplicity) from t. Returns "" if no such window exists.
        """
        if not s or not t or len(t) > len(s):
            return ""

        target_counts = Counter(t)
        required = len(target_counts)
        window_counts = {}
        formed = 0

        left = 0
        best_len = float("inf")
        best_left = 0

        for right, ch in enumerate(s):
            window_counts[ch] = window_counts.get(ch, 0) + 1
            if ch in target_counts and window_counts[ch] == target_counts[ch]:
                formed += 1

            # Contract left pointer greedily while window remains valid
            while left <= right and formed == required:
                curr_len = right - left + 1
                if curr_len < best_len:
                    best_len = curr_len
                    best_left = left

                left_ch = s[left]
                window_counts[left_ch] -= 1
                if left_ch in target_counts and window_counts[left_ch] < target_counts[left_ch]:
                    formed -= 1
                left += 1

        return "" if best_len == float("inf") else s[best_left : best_left + best_len]


def main():
    solver = Solution()

    # Test 1: Standard case
    assert solver.minWindow("ADOBECODEBANC", "ABC") == "BANC", "Test 1 Failed"

    # Test 2: Exact single char
    assert solver.minWindow("a", "a") == "a", "Test 2 Failed"

    # Test 3: Impossible multiplicity
    assert solver.minWindow("a", "aa") == "", "Test 3 Failed"

    # Test 4: Duplicates in t
    assert solver.minWindow("aaflslflsldkalskaaa", "aaa") == "aaa", "Test 4 Failed"

    print("All tests passed for LeetCode 76: Minimum Window Substring!")


if __name__ == "__main__":
    main()
