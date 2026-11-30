"""
LeetCode 167: Two Sum II - Input Array Is Sorted
Difficulty: Medium
Topic: Two Pointers & Arrays

Pattern: Bilateral Monotonic Target Convergence
Time Complexity: O(N)
Space Complexity: O(1) in-place
"""

from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        Finds two numbers that add up to target in a 1-indexed sorted array.
        Time: O(N)
        Space: O(1)
        """
        left, right = 0, len(numbers) - 1

        while left < right:
            curr_sum = numbers[left] + numbers[right]

            if curr_sum == target:
                return [left + 1, right + 1]  # 1-indexed
            elif curr_sum < target:
                left += 1
            else:
                right -= 1

        return []


def main():
    solver = Solution()

    # Test 1: numbers = [2,7,11,15], target = 9 -> [1, 2]
    assert solver.twoSum([2, 7, 11, 15], 9) == [1, 2], "Test 1 Failed"

    # Test 2: numbers = [2,3,4], target = 6 -> [1, 3]
    assert solver.twoSum([2, 3, 4], 6) == [1, 3], "Test 2 Failed"

    # Test 3: numbers = [-1,0], target = -1 -> [1, 2]
    assert solver.twoSum([-1, 0], -1) == [1, 2], "Test 3 Failed"

    print("All tests passed for LeetCode 167: Two Sum II - Input Array Is Sorted!")


if __name__ == "__main__":
    main()
