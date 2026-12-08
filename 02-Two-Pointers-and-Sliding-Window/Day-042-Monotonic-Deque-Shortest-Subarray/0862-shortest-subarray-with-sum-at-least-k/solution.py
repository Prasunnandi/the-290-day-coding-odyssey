"""
LeetCode 862: Shortest Subarray with Sum at Least K
Difficulty: Hard
Topic: Sliding Window, Prefix Sum, Monotonic Queue (Deque)

Pattern: Monotonic Increasing Prefix-Sum Deque
Time Complexity: O(N) amortized (each prefix index enters/leaves deque once)
Space Complexity: O(N) for prefix sums and deque
"""

from collections import deque
from typing import List


class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        """
        Finds length of shortest non-empty subarray with sum >= k.
        Handles negative values via monotonic increasing prefix-sum deque.
        """
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        dq = deque()
        min_len = n + 1

        for i in range(n + 1):
            # 1. Greedily contract valid left candidates from front
            while dq and prefix[i] - prefix[dq[0]] >= k:
                cand_len = i - dq.popleft()
                if cand_len < min_len:
                    min_len = cand_len

            # 2. Drop larger/equal prefix sums from back (strictly dominated by i)
            while dq and prefix[dq[-1]] >= prefix[i]:
                dq.pop()

            dq.append(i)

        return -1 if min_len > n else min_len


def main():
    solver = Solution()

    assert solver.shortestSubarray([1], 1) == 1, "Test 1 Failed"
    assert solver.shortestSubarray([1, 2], 4) == -1, "Test 2 Failed"
    assert solver.shortestSubarray([2, -1, 2], 3) == 3, "Test 3 Failed"
    assert solver.shortestSubarray([84, -37, 32, 40, 95], 167) == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 862: Shortest Subarray with Sum at Least K!")


if __name__ == "__main__":
    main()
