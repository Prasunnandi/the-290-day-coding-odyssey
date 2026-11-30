"""
LeetCode 15: 3Sum
Difficulty: Medium
Topic: Two Pointers & Sorting

Pattern: Sorted Triplet Two-Pointer Convergence with In-Place Deduplication
Time Complexity: O(N^2)
Space Complexity: O(1) auxiliary space beyond result list
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Finds all unique triplets [nums[i], nums[j], nums[k]] that sum to 0.
        Time: O(N^2)
        Space: O(1) auxiliary
        """
        nums.sort()
        n = len(nums)
        triplets = []

        for i in range(n - 2):
            # Early pruning: if smallest number > 0, sum cannot be 0
            if nums[i] > 0:
                break

            # Skip duplicate outer anchor values
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1

            while left < right:
                curr_sum = nums[i] + nums[left] + nums[right]

                if curr_sum < 0:
                    left += 1
                elif curr_sum > 0:
                    right -= 1
                else:
                    triplets.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate inner values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return triplets


def main():
    solver = Solution()

    # Test 1: standard 3Sum
    t1 = [-1, 0, 1, 2, -1, -4]
    r1 = solver.threeSum(t1)
    # Expected: [[-1, -1, 2], [-1, 0, 1]]
    assert len(r1) == 2, f"Test 1 Failed: {r1}"
    assert [-1, -1, 2] in r1 and [-1, 0, 1] in r1

    # Test 2: all zeroes
    assert solver.threeSum([0, 0, 0]) == [[0, 0, 0]], "Test 2 Failed"

    # Test 3: no solution
    assert solver.threeSum([0, 1, 1]) == [], "Test 3 Failed"

    print("All tests passed for LeetCode 15: 3Sum!")


if __name__ == "__main__":
    main()
