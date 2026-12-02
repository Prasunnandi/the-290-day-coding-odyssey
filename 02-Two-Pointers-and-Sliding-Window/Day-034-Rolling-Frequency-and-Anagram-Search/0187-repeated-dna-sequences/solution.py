"""
LeetCode 187: Repeated DNA Sequences
Difficulty: Medium
Topic: Sliding Window, Hash Table, Bit Manipulation, Rolling Hash

Pattern: 2-Bit Rolling Integer Bitmask Hashing (Base-4 Rabin-Karp)
Time Complexity: O(N) strictly single pass without O(10) slice hashing per step
Space Complexity: O(N) integer sets
"""

from typing import List


class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        """
        Finds all 10-letter-long DNA substrings occurring more than once.
        Encodes A=00, C=01, G=10, T=11 into a rolling 20-bit integer.
        """
        n = len(s)
        window_len = 10
        if n <= window_len:
            return []

        encode = {"A": 0, "C": 1, "G": 2, "T": 3}
        mask = (1 << (2 * window_len)) - 1  # 20-bit mask: 0xFFFFF

        rolling_hash = 0
        seen = set()
        added = set()
        result = []

        for i, ch in enumerate(s):
            # Shift left 2 bits, insert new nucleotide, drop top 2 bits beyond window_len
            rolling_hash = ((rolling_hash << 2) | encode[ch]) & mask

            if i >= window_len - 1:
                if rolling_hash in seen:
                    if rolling_hash not in added:
                        result.append(s[i - window_len + 1 : i + 1])
                        added.add(rolling_hash)
                else:
                    seen.add(rolling_hash)

        return result


def main():
    solver = Solution()

    # Test 1: Classic repeated DNA sequences
    res1 = sorted(solver.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"))
    assert res1 == ["AAAAACCCCC", "CCCCCAAAAA"], f"Test 1 Failed: {res1}"

    # Test 2: All identical overlapping 10-mers
    res2 = solver.findRepeatedDnaSequences("AAAAAAAAAAAAA")
    assert res2 == ["AAAAAAAAAA"], f"Test 2 Failed: {res2}"

    # Test 3: Too short (<= 10 chars)
    assert solver.findRepeatedDnaSequences("ACGTACGTAC") == [], "Test 3 Failed"

    print("All tests passed for LeetCode 187: Repeated DNA Sequences!")


if __name__ == "__main__":
    main()
