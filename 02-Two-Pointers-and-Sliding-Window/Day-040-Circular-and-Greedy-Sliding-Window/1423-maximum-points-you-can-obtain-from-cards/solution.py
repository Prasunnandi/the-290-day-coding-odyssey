"""
LeetCode 1423: Maximum Points You Can Obtain from Cards
Difficulty: Medium
Topic: Sliding Window, Prefix Sum, Arrays

Pattern: Complementary Interior Min-Sum Fixed Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant memory
"""

from typing import List


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        """
        Picking k cards from left/right ends leaves a contiguous interior block
        of length (N - k) unpicked. Maximizing our dual-end score is equivalent to
        minimizing the sum of that unpicked (N - k)-length middle window!
        """
        n = len(cardPoints)
        total_sum = sum(cardPoints)
        mid_len = n - k

        if mid_len == 0:
            return total_sum

        window_sum = sum(cardPoints[:mid_len])
        min_window_sum = window_sum

        for i in range(mid_len, n):
            window_sum += cardPoints[i] - cardPoints[i - mid_len]
            if window_sum < min_window_sum:
                min_window_sum = window_sum

        return total_sum - min_window_sum


def main():
    solver = Solution()

    # Test 1: [1,2,3,4,5,6,1], k = 3 -> 12 (1 + 6 + 5)
    assert solver.maxScore([1, 2, 3, 4, 5, 6, 1], 3) == 12, "Test 1 Failed"

    # Test 2: [2,2,2], k = 2 -> 4
    assert solver.maxScore([2, 2, 2], 2) == 4, "Test 2 Failed"

    # Test 3: k == n -> sum all cards
    assert solver.maxScore([9, 7, 7, 9, 7, 7, 9], 7) == 55, "Test 3 Failed"

    # Test 4: [1,1000,1], k = 1 -> 1
    assert solver.maxScore([1, 1000, 1], 1) == 1, "Test 4 Failed"

    print("All tests passed for LeetCode 1423: Maximum Points You Can Obtain from Cards!")


if __name__ == "__main__":
    main()
