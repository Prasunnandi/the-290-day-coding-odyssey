"""
LeetCode 923: 3Sum With Multiplicity
Difficulty: Medium
Topic: Two Pointers, Hash Table, Math, Combinatorics

Pattern: Value-Domain Combinatorial Arithmetic
Time Complexity: O(N + U^2) where U <= 101 is unique value range
Space Complexity: O(U) for frequency array
"""

from collections import Counter
from typing import List


class Solution:
    def threeSumMulti(self, arr: List[int], target: int) -> int:
        """
        Counts number of index tuples (i, j, k) with i < j < k such that
        arr[i] + arr[j] + arr[k] == target.
        Time: O(N + 101^2)
        Space: O(1) auxiliary (values in [0, 100])
        """
        MOD = 10**9 + 7
        count = Counter(arr)
        ans = 0

        # Unique keys sorted
        keys = sorted(count.keys())
        n_keys = len(keys)

        for i, x in enumerate(keys):
            cx = count[x]
            # Case 1: x == y == z (all 3 elements identical)
            if 3 * x == target and cx >= 3:
                ans = (ans + cx * (cx - 1) * (cx - 2) // 6) % MOD

            for j in range(i, n_keys):
                y = keys[j]
                cy = count[y]
                z = target - x - y

                if z < y or z not in count:
                    continue

                cz = count[z]

                # Case 2: x == y < z
                if x == y and y < z and cx >= 2:
                    ans = (ans + (cx * (cx - 1) // 2) * cz) % MOD

                # Case 3: x < y == z
                elif x < y and y == z and cy >= 2:
                    ans = (ans + cx * (cy * (cy - 1) // 2)) % MOD

                # Case 4: x < y < z (all 3 elements distinct)
                elif x < y and y < z:
                    ans = (ans + cx * cy * cz) % MOD

        return ans


def main():
    solver = Solution()

    # Test 1: arr = [1,1,2,2,3,3,4,4,5,5], target = 8 -> 20
    assert solver.threeSumMulti([1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8) == 20, "Test 1 Failed"

    # Test 2: arr = [1,1,2,2,2,2], target = 5 -> 12
    assert solver.threeSumMulti([1, 1, 2, 2, 2, 2], 5) == 12, "Test 2 Failed"

    # Test 3: arr = [2,1,3], target = 6 -> 1
    assert solver.threeSumMulti([2, 1, 3], 6) == 1, "Test 3 Failed"

    print("All tests passed for LeetCode 923: 3Sum With Multiplicity!")


if __name__ == "__main__":
    main()
