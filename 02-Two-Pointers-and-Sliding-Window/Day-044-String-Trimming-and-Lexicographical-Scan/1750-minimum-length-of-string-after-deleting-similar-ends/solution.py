"""
LeetCode 1750: Minimum Length of String After Deleting Similar Ends
Difficulty: Medium
Topic: Two Pointers & String

Pattern: Converging Matching-Run Prefix/Suffix Trimming
Time Complexity: O(N)
Space Complexity: O(1) strictly constant memory
"""


class Solution:
    def minimumLength(self, s: str) -> int:
        """
        Repeatedly trims matching non-intersecting prefix & suffix character runs.
        Single surviving middle character cannot be split and remains intact.
        """
        left, right = 0, len(s) - 1

        while left < right and s[left] == s[right]:
            target_ch = s[left]
            while left <= right and s[left] == target_ch:
                left += 1
            while right >= left and s[right] == target_ch:
                right -= 1

        return right - left + 1


def main():
    solver = Solution()

    assert solver.minimumLength("ca") == 2, "Test 1 Failed"
    assert solver.minimumLength("cabaabac") == 0, "Test 2 Failed"
    assert solver.minimumLength("aabccabba") == 3, "Test 3 Failed"
    assert solver.minimumLength("a") == 1, "Test 4 Failed"

    print("All tests passed for LeetCode 1750!")


if __name__ == "__main__":
    main()
