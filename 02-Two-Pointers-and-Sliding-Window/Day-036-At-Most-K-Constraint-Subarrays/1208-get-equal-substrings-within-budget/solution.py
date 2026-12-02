"""
LeetCode 1208: Get Equal Substrings Within Budget
Difficulty: Medium
Topic: Sliding Window & String

Pattern: On-the-Fly ASCII Transformation Budget Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant space (no auxiliary cost array)
"""


class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        """
        Finds the maximum length substring transformable from s to t
        with total character cost sum(|ord(s[i]) - ord(t[i])|) <= maxCost.
        """
        left = 0
        curr_cost = 0
        max_len = 0

        for right in range(len(s)):
            curr_cost += abs(ord(s[right]) - ord(t[right]))

            while curr_cost > maxCost:
                curr_cost -= abs(ord(s[left]) - ord(t[left]))
                left += 1

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len


def main():
    solver = Solution()

    # Test 1: "abcd", "bcdf", maxCost = 3 -> 3 ("abc" -> "bcd", cost 1+1+1=3)
    assert solver.equalSubstring("abcd", "bcdf", 3) == 3, "Test 1 Failed"

    # Test 2: "abcd", "cdef", maxCost = 3 -> 1
    assert solver.equalSubstring("abcd", "cdef", 3) == 1, "Test 2 Failed"

    # Test 3: "abcd", "acde", maxCost = 0 -> 1
    assert solver.equalSubstring("abcd", "acde", 0) == 1, "Test 3 Failed"

    # Test 4: Budget insufficient for any char
    assert solver.equalSubstring("az", "za", 2) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 1208: Get Equal Substrings Within Budget!")


if __name__ == "__main__":
    main()
