"""
LeetCode 2461: Maximum Sum of Distinct Subarrays With Length K
Difficulty: Medium
Topic: Sliding Window, Hash Table, Arrays

Pattern: Fixed-K Rolling Sum + Distinctness Map
Time Complexity: O(N)
Space Complexity: O(k) for window frequency map
"""

from collections import defaultdict
from typing import List


class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        """
        Finds maximum sum of any contiguous subarray of length k whose elements
        are all pairwise distinct. Returns 0 if no such subarray exists.
        """
        freq = defaultdict(int)
        curr_sum = 0
        max_sum = 0

        for right, num in enumerate(nums):
            curr_sum += num
            freq[num] += 1

            # Evict outgoing element once window exceeds width k
            if right >= k:
                out_num = nums[right - k]
                curr_sum -= out_num
                freq[out_num] -= 1
                if freq[out_num] == 0:
                    del freq[out_num]

            # Valid distinct window of size k has exactly k unique keys
            if right >= k - 1 and len(freq) == k:
                if curr_sum > max_sum:
                    max_sum = curr_sum

        return max_sum


def main():
    solver = Solution()

    # Test 1: [1,5,4,2,9,9,9], k = 3 -> 15 ([4, 2, 9])
    assert solver.maximumSubarraySum([1, 5, 4, 2, 9, 9, 9], 3) == 15, "Test 1 Failed"

    # Test 2: All identical [4,4,4], k = 3 -> 0
    assert solver.maximumSubarraySum([4, 4, 4], 3) == 0, "Test 2 Failed"

    # Test 3: k = 1 -> max element
    assert solver.maximumSubarraySum([1, 9, 2], 1) == 9, "Test 3 Failed"

    print("All tests passed for LeetCode 2461: Maximum Sum of Distinct Subarrays With Length K!")


if __name__ == "__main__":
    main()
