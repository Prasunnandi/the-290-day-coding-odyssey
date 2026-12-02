"""
LeetCode 904: Fruit Into Baskets
Difficulty: Medium
Topic: Sliding Window, Hash Table, Arrays

Pattern: At-Most-2-Distinct-Keys Dynamic Sliding Window
Time Complexity: O(N) amortized linear pass
Space Complexity: O(1) dictionary never stores more than 3 entries
"""

from collections import defaultdict
from typing import List


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        """
        Finds the length of the longest contiguous subarray with at most 2 distinct fruit types.
        Time: O(N), Space: O(1)
        """
        basket = defaultdict(int)
        left = 0
        max_fruits = 0

        for right, fruit in enumerate(fruits):
            basket[fruit] += 1

            while len(basket) > 2:
                left_fruit = fruits[left]
                basket[left_fruit] -= 1
                if basket[left_fruit] == 0:
                    del basket[left_fruit]
                left += 1

            curr_fruits = right - left + 1
            if curr_fruits > max_fruits:
                max_fruits = curr_fruits

        return max_fruits


def main():
    solver = Solution()

    # Test 1: [1, 2, 1] -> 3
    assert solver.totalFruit([1, 2, 1]) == 3, "Test 1 Failed"

    # Test 2: [0, 1, 2, 2] -> 3 ([1, 2, 2])
    assert solver.totalFruit([0, 1, 2, 2]) == 3, "Test 2 Failed"

    # Test 3: [1, 2, 3, 2, 2] -> 4 ([2, 3, 2, 2])
    assert solver.totalFruit([1, 2, 3, 2, 2]) == 4, "Test 3 Failed"

    # Test 4: [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4] -> 5 ([1, 2, 1, 1, 2])
    assert solver.totalFruit([3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]) == 5, "Test 4 Failed"

    print("All tests passed for LeetCode 904: Fruit Into Baskets!")


if __name__ == "__main__":
    main()
