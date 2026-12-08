"""
LeetCode 1163: Last Substring in Lexicographical Order
Difficulty: Hard
Topic: Two Pointers & String

Pattern: Duval Two-Pointer Suffix Dominance Elimination
Time Complexity: O(N) linear time without suffix array construction
Space Complexity: O(1) strictly constant auxiliary space
"""


class Solution:
    def lastSubstring(self, s: str) -> str:
        """
        Finds the lexicographically largest substring of s.
        Key theorem: Any optimal substring MUST extend all the way to the end of s (a suffix),
        because appending extra characters strictly increases lexicographical rank!
        """
        i = 0   # Leading best candidate suffix start
        j = 1   # Challenger suffix start
        k = 0   # Matched prefix length between suffix(i) and suffix(j)
        n = len(s)

        while j + k < n:
            if s[i + k] == s[j + k]:
                k += 1
            elif s[i + k] < s[j + k]:
                # Challenger wins! Eliminate all starts [i .. i + k] in O(1) jump.
                i = max(i + k + 1, j)
                j = i + 1
                k = 0
            else:
                # Candidate holds! Eliminate challenger starts [j .. j + k].
                j = j + k + 1
                k = 0

        return s[i:]


def main():
    solver = Solution()

    assert solver.lastSubstring("abab") == "bab", "Test 1 Failed"
    assert solver.lastSubstring("leetcode") == "tcode", "Test 2 Failed"
    assert solver.lastSubstring("cacacb") == "cb", "Test 3 Failed"
    assert solver.lastSubstring("aaaaaa") == "aaaaaa", "Test 4 Failed"

    print("All tests passed for LeetCode 1163!")


if __name__ == "__main__":
    main()
