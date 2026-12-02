"""
LeetCode 567: Permutation in String
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Fixed-Size Frequency Window with O(1) Match Counter
Time Complexity: O(|s1| + |s2|)
Space Complexity: O(1) fixed 26-letter alphabet arrays
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        Returns True if s2 contains a permutation (anagram) of s1 as a substring.
        Maintains `matches` count across 26 characters so each slide is O(1).
        """
        len1, len2 = len(s1), len(s2)
        if len1 > len2:
            return False

        s1_count = [0] * 26
        win_count = [0] * 26
        base = ord("a")

        for i in range(len1):
            s1_count[ord(s1[i]) - base] += 1
            win_count[ord(s2[i]) - base] += 1

        matches = sum(1 for c in range(26) if s1_count[c] == win_count[c])
        if matches == 26:
            return True

        for i in range(len1, len2):
            # 1. Add incoming right character
            in_idx = ord(s2[i]) - base
            win_count[in_idx] += 1
            if win_count[in_idx] == s1_count[in_idx]:
                matches += 1
            elif win_count[in_idx] == s1_count[in_idx] + 1:
                matches -= 1

            # 2. Remove outgoing left character
            out_idx = ord(s2[i - len1]) - base
            win_count[out_idx] -= 1
            if win_count[out_idx] == s1_count[out_idx]:
                matches += 1
            elif win_count[out_idx] == s1_count[out_idx] - 1:
                matches -= 1

            if matches == 26:
                return True

        return False


def main():
    solver = Solution()

    # Test 1: Contains "ba"
    assert solver.checkInclusion("ab", "eidbaooo") is True, "Test 1 Failed"

    # Test 2: Does not contain permutation
    assert solver.checkInclusion("ab", "eidboaoo") is False, "Test 2 Failed"

    # Test 3: s1 longer than s2
    assert solver.checkInclusion("abc", "ab") is False, "Test 3 Failed"

    # Test 4: Exact full string permutation
    assert solver.checkInclusion("adc", "dcda") is True, "Test 4 Failed"

    print("All tests passed for LeetCode 567: Permutation in String!")


if __name__ == "__main__":
    main()
