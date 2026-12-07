"""
LeetCode 2516: Take K of Each Character From Left and Right
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Complement Middle Substring Frequency Ceiling
Time Complexity: O(N)
Space Complexity: O(1) fixed 3-character counters ('a', 'b', 'c')
"""


class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        """
        Minimizes minutes to take >= k copies of each 'a', 'b', 'c' from ends
        by maximizing the contiguous interior window we leave untouched,
        keeping remaining outside character counts >= k.
        """
        if k == 0:
            return 0

        total = [0, 0, 0]
        base = ord("a")
        for ch in s:
            total[ord(ch) - base] += 1

        # If any character appears fewer than k times globally, impossible
        if min(total) < k:
            return -1

        # Maximum allowed frequency inside skipped middle window
        limit = [total[0] - k, total[1] - k, total[2] - k]
        window = [0, 0, 0]

        left = 0
        max_middle = 0

        for right, ch in enumerate(s):
            idx = ord(ch) - base
            window[idx] += 1

            while window[idx] > limit[idx]:
                window[ord(s[left]) - base] -= 1
                left += 1

            curr_len = right - left + 1
            if curr_len > max_middle:
                max_middle = curr_len

        return len(s) - max_middle


def main():
    solver = Solution()

    # Test 1: "aabaaaacaabc", k = 2 -> 8 (skip "aaaa")
    assert solver.takeCharacters("aabaaaacaabc", 2) == 8, "Test 1 Failed"

    # Test 2: Impossible "a", k = 1 -> -1
    assert solver.takeCharacters("a", 1) == -1, "Test 2 Failed"

    # Test 3: k = 0 -> 0
    assert solver.takeCharacters("abc", 0) == 0, "Test 3 Failed"

    # Test 4: Exact minimum string "abc", k = 1 -> 3
    assert solver.takeCharacters("abc", 1) == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 2516: Take K of Each Character From Left and Right!")


if __name__ == "__main__":
    main()
