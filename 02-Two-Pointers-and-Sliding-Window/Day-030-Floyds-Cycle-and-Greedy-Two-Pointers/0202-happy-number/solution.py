"""
LeetCode 202: Happy Number
Difficulty: Easy
Topic: Two Pointers, Hash Table, Math

Pattern: Floyd's Tortoise & Hare Implicit Cycle Detection
Time Complexity: O(log N)
Space Complexity: O(1) strictly constant space
"""


class Solution:
    def _next_number(self, n: int) -> int:
        """Computes the sum of squares of digits of n."""
        total = 0
        while n > 0:
            n, digit = divmod(n, 10)
            total += digit * digit
        return total

    def isHappy(self, n: int) -> bool:
        """
        Determines if n reaches 1 using Floyd's slow/fast pointers.
        Time: O(log N), Space: O(1)
        """
        slow = n
        fast = self._next_number(n)

        while fast != 1 and slow != fast:
            slow = self._next_number(slow)
            fast = self._next_number(self._next_number(fast))

        return fast == 1

    def isHappyHashSet(self, n: int) -> bool:
        """
        Alternative Approach: Hash Set tracking visited sequence states.
        Time: O(log N), Space: O(log N)
        """
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = self._next_number(n)
        return n == 1


def main():
    solver = Solution()

    # Test 1: Happy number 19 -> 82 -> 68 -> 100 -> 1
    assert solver.isHappy(19) is True, "Test 1 Failed"

    # Test 2: Cycle number 2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4
    assert solver.isHappy(2) is False, "Test 2 Failed"

    # Test 3: Boundary n = 1
    assert solver.isHappy(1) is True, "Test 3 Failed"

    # Test 4: Cross-verify against HashSet variant
    for val in [7, 10, 4, 28, 100, 999]:
        assert solver.isHappy(val) == solver.isHappyHashSet(val), f"Mismatch at {val}"

    print("All tests passed for LeetCode 202: Happy Number!")


if __name__ == "__main__":
    main()
