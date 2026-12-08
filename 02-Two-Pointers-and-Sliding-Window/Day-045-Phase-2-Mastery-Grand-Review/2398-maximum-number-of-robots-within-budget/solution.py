"""
LeetCode 2398: Maximum Number of Robots Within Budget
Difficulty: Hard
Topic: Sliding Window, Monotonic Queue (Deque), Greedy

Pattern: Monotonic Max Deque + Rolling Sum Window
Time Complexity: O(N) single amortized pass
Space Complexity: O(N) for deque
"""

from collections import deque
from typing import List


class Solution:
    def maximumRobots(self, chargeTimes: List[int], runningCosts: List[int], budget: int) -> int:
        """
        Finds maximum consecutive robots `k` such that:
        max(chargeTimes[left .. right]) + k * sum(runningCosts[left .. right]) <= budget.
        """
        dq = deque()  # Stores indices with decreasing chargeTimes
        left = 0
        running_sum = 0
        max_robots = 0

        for right in range(len(chargeTimes)):
            while dq and chargeTimes[dq[-1]] <= chargeTimes[right]:
                dq.pop()
            dq.append(right)

            running_sum += runningCosts[right]

            while left <= right and (chargeTimes[dq[0]] + (right - left + 1) * running_sum) > budget:
                running_sum -= runningCosts[left]
                left += 1
                if dq[0] < left:
                    dq.popleft()

            curr_robots = right - left + 1
            if curr_robots > max_robots:
                max_robots = curr_robots

        return max_robots


def main():
    solver = Solution()

    # Test 1: Standard case -> 3
    assert solver.maximumRobots([3, 6, 1, 3, 4], [2, 1, 3, 4, 5], 25) == 3, "Test 1 Failed"

    # Test 2: Budget too small -> 0
    assert solver.maximumRobots([11, 12, 19], [10, 8, 7], 19) == 0, "Test 2 Failed"

    # Test 3: Single robot valid
    assert solver.maximumRobots([5], [5], 10) == 1, "Test 3 Failed"

    print("All tests passed for LeetCode 2398: Maximum Number of Robots Within Budget!")


if __name__ == "__main__":
    main()
