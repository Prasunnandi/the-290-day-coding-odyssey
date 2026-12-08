"""
LeetCode 792: Number of Matching Subsequences
Difficulty: Medium
Topic: Two Pointers, Hash Table, String

Pattern: Next-Character Waiting Buckets (Parallel State Pointers)
Time Complexity: O(|s| + Sum(|w|)) single scan over s
Space Complexity: O(|words|) iterator references in 26 buckets
"""

from typing import List


class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:
        """
        Counts how many words in `words` are subsequences of `s`.
        Groups word iterators into 26 buckets indexed by their next expected character.
        """
        buckets = [[] for _ in range(26)]
        base = ord("a")

        for w in words:
            it = iter(w)
            buckets[ord(next(it)) - base].append(it)

        matched_count = 0

        for ch in s:
            idx = ord(ch) - base
            waiting = buckets[idx]
            buckets[idx] = []  # Clear before iterating to handle repeated char moves cleanly

            for it in waiting:
                nxt = next(it, None)
                if nxt is None:
                    matched_count += 1
                else:
                    buckets[ord(nxt) - base].append(it)

        return matched_count


def main():
    solver = Solution()

    assert solver.numMatchingSubseq("abcde", ["a", "bb", "acd", "ace"]) == 3, "Test 1 Failed"
    assert solver.numMatchingSubseq("dsahjpjauf", ["ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"]) == 2, "Test 2 Failed"
    assert solver.numMatchingSubseq("aaaa", ["aa", "aa", "aaaaa"]) == 2, "Test 3 Failed"

    print("All tests passed for LeetCode 792!")


if __name__ == "__main__":
    main()
