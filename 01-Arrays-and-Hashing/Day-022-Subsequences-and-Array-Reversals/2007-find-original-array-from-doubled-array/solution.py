"""
LeetCode 2007: Find Original Array From Doubled Array
Difficulty: Medium
Topic: Arrays, Hash Table, Greedy, Sorting

Pattern: Frequency Tabulation & Greedy Smallest Match
Time Complexity: O(N log N)
Space Complexity: O(N)
"""

from collections import Counter
from typing import List


class Solution:
    def findOriginalArray(self, changed: List[int]) -> List[int]:
        """
        Reconstructs the original array from doubled array.
        Returns empty list if impossible.
        """
        # If length is odd, cannot be doubled
        if len(changed) % 2 != 0:
            return []

        counts = Counter(changed)
        original = []

        # Process sorted unique keys to pair up greedily from smallest
        for x in sorted(counts.keys()):
            if counts[x] == 0:
                continue

            # Special handling for zero: 0 pairs with 0
            if x == 0:
                if counts[0] % 2 != 0:
                    return []
                original.extend([0] * (counts[0] // 2))
                counts[0] = 0
            else:
                req = counts[x]
                doubled = 2 * x

                # If we don't have enough doubled values, invalid
                if counts[doubled] < req:
                    return []

                original.extend([x] * req)
                counts[doubled] -= req
                counts[x] = 0

        return original


def main():
    solver = Solution()

    # Test 1: valid doubled array
    test1 = [1, 3, 4, 2, 6, 8]
    res1 = sorted(solver.findOriginalArray(test1))
    assert res1 == [1, 3, 4], f"Test 1 Failed: {res1}"

    # Test 2: invalid doubled array (odd elements)
    test2 = [6, 3, 0, 1]
    assert solver.findOriginalArray(test2) == [], "Test 2 Failed"

    # Test 3: array with zeroes
    test3 = [0, 0, 0, 0]
    assert solver.findOriginalArray(test3) == [0, 0], "Test 3 Failed"

    # Test 4: odd zeroes
    test4 = [0, 0, 0]
    assert solver.findOriginalArray(test4) == [], "Test 4 Failed"

    print("All tests passed for LeetCode 2007: Find Original Array From Doubled Array!")


if __name__ == "__main__":
    main()
