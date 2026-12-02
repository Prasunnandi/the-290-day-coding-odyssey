"""
LeetCode 1343: Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold
Difficulty: Medium
Topic: Sliding Window & Arrays

Pattern: Fixed-K Rolling Sum with Integer Target Scaling
Time Complexity: O(N)
Space Complexity: O(1)
"""

from typing import List


class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        """
        Counts length-k contiguous subarrays whose average >= threshold.
        Avoids float division completely by checking window_sum >= k * threshold.
        """
        target_sum = k * threshold
        window_sum = sum(arr[:k])
        count = 1 if window_sum >= target_sum else 0

        for i in range(k, len(arr)):
            window_sum += arr[i] - arr[i - k]
            if window_sum >= target_sum:
                count += 1

        return count


def main():
    solver = Solution()

    # Test 1: [2,2,2,2,5,5,5,8], k = 3, threshold = 4 -> 3 ([2,5,5], [5,5,5], [5,5,8])
    assert solver.numOfSubarrays([2, 2, 2, 2, 5, 5, 5, 8], 3, 4) == 3, "Test 1 Failed"

    # Test 2: [11,13,17,23,29,31,7,5,2,3], k = 3, threshold = 5 -> 6
    assert solver.numOfSubarrays([11, 13, 17, 23, 29, 31, 7, 5, 2, 3], 3, 5) == 6, "Test 2 Failed"

    # Test 3: None qualify
    assert solver.numOfSubarrays([1, 1, 1, 1], 2, 5) == 0, "Test 3 Failed"

    print("All tests passed for LeetCode 1343!")


if __name__ == "__main__":
    main()
