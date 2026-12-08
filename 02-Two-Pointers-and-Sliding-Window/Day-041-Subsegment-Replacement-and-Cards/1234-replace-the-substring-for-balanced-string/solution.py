"""
LeetCode 1234: Replace the Substring for Balanced String
Difficulty: Medium
Topic: Sliding Window & String

Pattern: Outer-Frequency Ceiling Sliding Window
Time Complexity: O(N)
Space Complexity: O(1) 4-character map ('Q', 'W', 'E', 'R')
"""

from collections import Counter


class Solution:
    def balancedString(self, s: str) -> int:
        """
        Finds minimum length substring to replace so Q, W, E, R each appear n // 4 times.
        Window [left .. right] can balance `s` iff all character counts OUTSIDE it are <= n // 4.
        """
        n = len(s)
        req = n // 4
        outside = Counter(s)

        if all(outside[c] <= req for c in "QWER"):
            return 0

        left = 0
        min_len = n

        for right, ch in enumerate(s):
            outside[ch] -= 1

            while left <= right and all(outside[c] <= req for c in "QWER"):
                curr_len = right - left + 1
                if curr_len < min_len:
                    min_len = curr_len
                outside[s[left]] += 1
                left += 1

        return min_len


def main():
    solver = Solution()

    assert solver.balancedString("QWER") == 0, "Test 1 Failed"
    assert solver.balancedString("QQWE") == 1, "Test 2 Failed"
    assert solver.balancedString("QQQW") == 2, "Test 3 Failed"
    assert solver.balancedString("QQQQ") == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 1234!")


if __name__ == "__main__":
    main()
