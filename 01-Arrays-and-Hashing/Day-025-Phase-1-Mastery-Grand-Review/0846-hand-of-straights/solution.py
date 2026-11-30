"""
LeetCode 846: Hand of Straights
Difficulty: Medium
Topic: Arrays, Hash Table, Greedy, Sorting

Pattern: Monotonic Greedy Sequence Frequency Elimination
Time Complexity: O(N log N)
Space Complexity: O(N)
"""

from collections import Counter
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        """
        Determines whether the hand of cards can be partitioned into
        consecutive groups of size groupSize.
        """
        n = len(hand)
        if n % groupSize != 0:
            return False

        counts = Counter(hand)

        # Process keys in ascending order
        for card in sorted(counts.keys()):
            if counts[card] > 0:
                needed = counts[card]
                # Form consecutive run [card, card + 1, ..., card + groupSize - 1]
                for next_card in range(card, card + groupSize):
                    if counts[next_card] < needed:
                        return False
                    counts[next_card] -= needed

        return True


def main():
    solver = Solution()

    # Test 1: hand = [1,2,3,6,2,3,4,7,8], groupSize = 3 -> True ([1,2,3], [2,3,4], [6,7,8])
    assert solver.isNStraightHand([1, 2, 3, 6, 2, 3, 4, 7, 8], 3) is True, "Test 1 Failed"

    # Test 2: hand = [1,2,3,4,5], groupSize = 4 -> False
    assert solver.isNStraightHand([1, 2, 3, 4, 5], 4) is False, "Test 2 Failed"

    # Test 3: groupSize = 1 -> True
    assert solver.isNStraightHand([5, 1, 9], 1) is True, "Test 3 Failed"

    print("All tests passed for LeetCode 846: Hand of Straights!")


if __name__ == "__main__":
    main()
