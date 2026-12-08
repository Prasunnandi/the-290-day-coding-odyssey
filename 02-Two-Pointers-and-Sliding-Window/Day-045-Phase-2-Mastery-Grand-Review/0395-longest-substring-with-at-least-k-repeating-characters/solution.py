"""
LeetCode 395: Longest Substring with At Least K Repeating Characters
Difficulty: Medium
Topic: Sliding Window, Divide and Conquer, String

Pattern: Fixed-Unique-Cardinality Sliding Window Enumeration
Time Complexity: O(26 * N) = O(N) linear pass across up to 26 target unique counts
Space Complexity: O(1) fixed 26-letter frequency table
"""


class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        """
        Finds the longest substring where every present character appears >= k times.
        Restores sliding-window monotonicity by locking the exact allowed number of
        unique characters `target_unique` in [1 .. total_unique(s)].
        """
        if k <= 1:
            return len(s)
        if k > len(s):
            return 0

        max_unique = len(set(s))
        best_len = 0
        base = ord("a")

        for target_unique in range(1, max_unique + 1):
            counts = [0] * 26
            left = 0
            unique_in_win = 0
            at_least_k = 0

            for right, ch in enumerate(s):
                idx = ord(ch) - base
                if counts[idx] == 0:
                    unique_in_win += 1
                counts[idx] += 1
                if counts[idx] == k:
                    at_least_k += 1

                while unique_in_win > target_unique:
                    left_idx = ord(s[left]) - base
                    if counts[left_idx] == k:
                        at_least_k -= 1
                    counts[left_idx] -= 1
                    if counts[left_idx] == 0:
                        unique_in_win -= 1
                    left += 1

                if unique_in_win == target_unique and unique_in_win == at_least_k:
                    curr_len = right - left + 1
                    if curr_len > best_len:
                        best_len = curr_len

        return best_len


def main():
    solver = Solution()

    # Test 1: "aaabb", k = 3 -> 3 ("aaa")
    assert solver.longestSubstring("aaabb", 3) == 3, "Test 1 Failed"

    # Test 2: "ababbc", k = 2 -> 5 ("ababb")
    assert solver.longestSubstring("ababbc", 2) == 5, "Test 2 Failed"

    # Test 3: None qualify
    assert solver.longestSubstring("abcdefg", 2) == 0, "Test 3 Failed"

    # Test 4: k = 1 -> whole string
    assert solver.longestSubstring("abc", 1) == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 395!")


if __name__ == "__main__":
    main()
