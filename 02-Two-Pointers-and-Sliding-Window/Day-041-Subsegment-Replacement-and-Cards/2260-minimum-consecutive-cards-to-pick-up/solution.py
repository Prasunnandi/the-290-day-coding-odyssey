"""
LeetCode 2260: Minimum Consecutive Cards to Pick Up
Difficulty: Medium
Topic: Sliding Window, Hash Table

Pattern: Nearest-Duplicate Index Hash Map
Time Complexity: O(N)
Space Complexity: O(U) unique cards
"""

from typing import List


class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        """
        Finds the shortest contiguous subarray containing at least one matching pair.
        The shortest matching span between identical values always occurs between
        adjacent occurrences tracked via a `last_seen` map.
        """
        last_seen = {}
        min_pickup = float("inf")

        for i, card in enumerate(cards):
            if card in last_seen:
                dist = i - last_seen[card] + 1
                if dist < min_pickup:
                    min_pickup = dist
            last_seen[card] = i

        return -1 if min_pickup == float("inf") else min_pickup


def main():
    solver = Solution()

    assert solver.minimumCardPickup([3, 4, 2, 3, 4, 7]) == 4, "Test 1 Failed"
    assert solver.minimumCardPickup([1, 0, 5, 3]) == -1, "Test 2 Failed"
    assert solver.minimumCardPickup([7, 7]) == 2, "Test 3 Failed"

    print("All tests passed for LeetCode 2260!")


if __name__ == "__main__":
    main()
