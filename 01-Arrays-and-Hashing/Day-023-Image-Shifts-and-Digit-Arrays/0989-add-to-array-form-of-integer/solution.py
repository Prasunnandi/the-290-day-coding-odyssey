"""
LeetCode 989: Add to Array-Form of Integer
Difficulty: Easy
Topic: Arrays & Math

Pattern: Place-Value Ingestion & Carry Ripple
Time Complexity: O(max(N, log10(k)))
Space Complexity: O(1) auxiliary space beyond result list.
"""

from typing import List


class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        """
        Adds integer k to the array-form number num.
        Folds k directly into the running carry.
        """
        result = []
        i = len(num) - 1

        while i >= 0 or k > 0:
            if i >= 0:
                k += num[i]
                i -= 1

            result.append(k % 10)
            k //= 10

        result.reverse()
        return result


def main():
    solver = Solution()

    # Test 1: num = [1,2,0,0], k = 34 -> [1,2,3,4]
    assert solver.addToArrayForm([1, 2, 0, 0], 34) == [1, 2, 3, 4], "Test 1 Failed"

    # Test 2: num = [2,7,4], k = 181 -> [4,5,5]
    assert solver.addToArrayForm([2, 7, 4], 181) == [4, 5, 5], "Test 2 Failed"

    # Test 3: num = [2,1,5], k = 806 -> [1,0,2,1]
    assert solver.addToArrayForm([2, 1, 5], 806) == [1, 0, 2, 1], "Test 3 Failed"

    # Test 4: num = [0], k = 23 -> [2, 3]
    assert solver.addToArrayForm([0], 23) == [2, 3], "Test 4 Failed"

    print("All tests passed for LeetCode 989: Add to Array-Form of Integer!")


if __name__ == "__main__":
    main()
