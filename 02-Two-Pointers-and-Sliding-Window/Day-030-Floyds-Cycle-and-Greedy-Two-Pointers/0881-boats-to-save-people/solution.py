"""
LeetCode 881: Boats to Save People
Difficulty: Medium
Topic: Two Pointers, Greedy, Sorting

Pattern: Sorted Greedy Heavy-Light Extremal Pairing
Time Complexity: O(N log N)
Space Complexity: O(1) auxiliary space beyond sorting
"""

from typing import List


class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        """
        Calculates minimum number of boats (capacity `limit`, max 2 people/boat).
        Always board the heaviest remaining person and pair with the lightest if within limit.
        """
        people.sort()
        left, right = 0, len(people) - 1
        boats = 0

        while left <= right:
            # Always place heaviest person people[right] on this boat.
            # Pair with lightest person people[left] if their combined weight fits.
            if people[left] + people[right] <= limit:
                left += 1
            right -= 1
            boats += 1

        return boats


def main():
    solver = Solution()

    # Test 1: people = [1, 2], limit = 3 -> 1
    assert solver.numRescueBoats([1, 2], 3) == 1, "Test 1 Failed"

    # Test 2: people = [3, 2, 2, 1], limit = 3 -> 3 ([3], [2,1], [2])
    assert solver.numRescueBoats([3, 2, 2, 1], 3) == 3, "Test 2 Failed"

    # Test 3: people = [3, 5, 3, 4], limit = 5 -> 4
    assert solver.numRescueBoats([3, 5, 3, 4], 5) == 4, "Test 3 Failed"

    # Test 4: Single person
    assert solver.numRescueBoats([4], 4) == 1, "Test 4 Failed"

    print("All tests passed for LeetCode 881: Boats to Save People!")


if __name__ == "__main__":
    main()
