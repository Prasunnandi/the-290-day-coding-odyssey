"""
LeetCode 438: Find All Anagrams in a String
Difficulty: Medium
Topic: Sliding Window, Hash Table, String

Pattern: Fixed-Size Frequency Window + O(1) Match Indexing
Time Complexity: O(|s| + |p|)
Space Complexity: O(1) auxiliary space beyond output indices
"""

from typing import List


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        """
        Finds all start indices of p's anagrams in s.
        Uses exact alphabet match counter so each slide runs in O(1).
        """
        n, k = len(s), len(p)
        if k > n:
            return []

        p_count = [0] * 26
        win_count = [0] * 26
        base = ord("a")

        for i in range(k):
            p_count[ord(p[i]) - base] += 1
            win_count[ord(s[i]) - base] += 1

        matches = sum(1 for c in range(26) if p_count[c] == win_count[c])
        result = [0] if matches == 26 else []

        for i in range(k, n):
            in_idx = ord(s[i]) - base
            win_count[in_idx] += 1
            if win_count[in_idx] == p_count[in_idx]:
                matches += 1
            elif win_count[in_idx] == p_count[in_idx] + 1:
                matches -= 1

            out_idx = ord(s[i - k]) - base
            win_count[out_idx] -= 1
            if win_count[out_idx] == p_count[out_idx]:
                matches += 1
            elif win_count[out_idx] == p_count[out_idx] - 1:
                matches -= 1

            if matches == 26:
                result.append(i - k + 1)

        return result


def main():
    solver = Solution()

    # Test 1: "cbaebabacd", "abc" -> [0, 6]
    assert solver.findAnagrams("cbaebabacd", "abc") == [0, 6], "Test 1 Failed"

    # Test 2: "abab", "ab" -> [0, 1, 2]
    assert solver.findAnagrams("abab", "ab") == [0, 1, 2], "Test 2 Failed"

    # Test 3: p longer than s -> []
    assert solver.findAnagrams("a", "ab") == [], "Test 3 Failed"

    print("All tests passed for LeetCode 438: Find All Anagrams in a String!")


if __name__ == "__main__":
    main()
