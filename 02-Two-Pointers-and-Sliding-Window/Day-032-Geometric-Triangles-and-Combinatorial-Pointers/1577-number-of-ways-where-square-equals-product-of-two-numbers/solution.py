"""
LeetCode 1577: Number of Ways Where Square Equals Product of Two Numbers
Difficulty: Medium
Topic: Two Pointers, Hash Table, Math, Sorting

Pattern: Frequency-Compressed Sorted Product Two Pointers
Time Complexity: O(U1 * U2 + N log N + M log M) where U1 <= N, U2 <= M
Space Complexity: O(N + M) for compressed value-frequency structures
"""

from collections import Counter
from typing import List


class Solution:
    def _count_one_direction(self, squares_arr: List[int], factors_arr: List[int]) -> int:
        """
        Counts pairs (j < k) in factors_arr such that factors_arr[j] * factors_arr[k] == x^2
        for each element x in squares_arr.
        Compresses duplicate values into sorted (value, freq) tuples for fast Two Pointers.
        """
        if len(factors_arr) < 2:
            return 0

        sq_freq = Counter(squares_arr)
        factor_pairs = sorted(Counter(factors_arr).items())  # sorted ascending by value
        u = len(factor_pairs)
        min_sq = factor_pairs[0][0] ** 2
        max_sq = factor_pairs[-1][0] ** 2

        ways = 0
        for x, cx in sq_freq.items():
            target = x * x
            if target < min_sq or target > max_sq:
                continue

            left, right = 0, u - 1
            while left <= right:
                vl, fl = factor_pairs[left]
                vr, fr = factor_pairs[right]
                prod = vl * vr

                if prod < target:
                    left += 1
                elif prod > target:
                    right -= 1
                else:
                    if left == right:
                        # Choose 2 distinct indices among identical factor value vl
                        ways += cx * (fl * (fl - 1) // 2)
                        break
                    else:
                        ways += cx * (fl * fr)
                        left += 1
                        right -= 1

        return ways

    def numTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        """Counts both Type 1 (nums1^2 == nums2 pair) and Type 2 (nums2^2 == nums1 pair)."""
        return (
            self._count_one_direction(nums1, nums2)
            + self._count_one_direction(nums2, nums1)
        )


def main():
    solver = Solution()

    # Test 1: [7, 4], [5, 2, 8, 9] -> 1 (4^2 == 2 * 8)
    assert solver.numTriplets([7, 4], [5, 2, 8, 9]) == 1, "Test 1 Failed"

    # Test 2: [1, 1], [1, 1, 1] -> Type 1: 2 * 3C2 = 6; Type 2: 3 * 2C2 = 3 -> Total 9
    assert solver.numTriplets([1, 1], [1, 1, 1]) == 9, "Test 2 Failed"

    # Test 3: [7, 7, 8, 3], [1, 2, 9, 7] -> 2 (7^2 == 7*7? only Type 2: 7^2 = 7*7 -> 1? Wait 3^2 = 1*9 (1) and 7^2 = 7*7 (1) -> 2)
    assert solver.numTriplets([7, 7, 8, 3], [1, 2, 9, 7]) == 2, "Test 3 Failed"

    # Test 4: Overflow scale values 100000^2 = 100000 * 100000
    assert solver.numTriplets([100000, 100000], [100000, 100000]) == 4, "Test 4 Failed"

    print("All tests passed for LeetCode 1577: Number of Ways Where Square Equals Product of Two Numbers!")


if __name__ == "__main__":
    main()
