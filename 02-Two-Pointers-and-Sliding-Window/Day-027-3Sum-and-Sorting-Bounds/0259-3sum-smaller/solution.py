"""
LeetCode 259: 3Sum Smaller
Difficulty: Medium
Topic: Two Pointers & Arrays

Pattern: Monotonic Interval Cardinality Accumulation
Time Complexity: O(N^2)
Space Complexity: O(1) in-place
"""

from typing import List


class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        """
        Counts index triplets (i, j, k) with i < j < k and nums[i] + nums[j] + nums[k] < target.
        Time: O(N^2)
        Space: O(1)
        """
        nums.sort()
        n = len(nums)
        count = 0

        for i in range(n - 2):
            left, right = i + 1, n - 1

            while left < right:
                curr_sum = nums[i] + nums[left] + nums[right]

                if curr_sum < target:
                    # If sum with right is < target, then sum with ANY k in [left + 1 ... right]
                    # is also < target because nums is sorted!
                    count += (right - left)
                    left += 1
                else:
                    right -= 1

        return count


def main():
    solver = Solution()

    # Test 1: nums = [-2,0,1,3], target = 2 -> 2 ([-2,0,1] and [-2,0,3])
    assert solver.threeSumSmaller([-2, 0, 1, 3], 2) == 2, "Test 1 Failed"

    # Test 2: empty array
    assert solver.threeSumSmaller([], 0) == 0, "Test 2 Failed"

    # Test 3: nums = [0], target = 0
    assert solver.threeSumSmaller([0], 0) == 0, "Test 3 Failed"

    # Test 4: nums = [3, 1, 0, -2], target = 4 -> 3
    assert solver.threeSumSmaller([3, 1, 0, -2], 4) == 3, "Test 4 Failed"

    print("All tests passed for LeetCode 259: 3Sum Smaller!")


if __name__ == "__main__":
    main()
