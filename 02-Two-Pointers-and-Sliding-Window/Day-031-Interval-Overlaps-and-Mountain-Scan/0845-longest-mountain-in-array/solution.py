"""
LeetCode 845: Longest Mountain in Array
Difficulty: Medium
Topic: Two Pointers & Arrays

Pattern: Base-to-Peak-to-Valley Two-Pointer Scan
Time Complexity: O(N) single pass
Space Complexity: O(1) strictly constant space
"""

from typing import List


class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        """
        Finds length of longest contiguous mountain subarray (>= 3 elements,
        strictly ascending then strictly descending).
        Time: O(N), Space: O(1)
        """
        n = len(arr)
        longest = 0
        base = 0

        while base < n:
            end = base
            # Must start with a strictly rising slope
            if end + 1 < n and arr[end] < arr[end + 1]:
                while end + 1 < n and arr[end] < arr[end + 1]:
                    end += 1

                # `end` is now peak; check for a strictly falling slope
                if end + 1 < n and arr[end] > arr[end + 1]:
                    while end + 1 < n and arr[end] > arr[end + 1]:
                        end += 1
                    longest = max(longest, end - base + 1)

            # Advance `base` to trailing valley `end` (or step +1 if no ascent occurred)
            base = max(end, base + 1)

        return longest


def main():
    solver = Solution()

    # Test 1: [2, 1, 4, 7, 3, 2, 5] -> mountain [1, 4, 7, 3, 2] of len 5
    assert solver.longestMountain([2, 1, 4, 7, 3, 2, 5]) == 5, "Test 1 Failed"

    # Test 2: Plateau [2, 2, 2] -> 0
    assert solver.longestMountain([2, 2, 2]) == 0, "Test 2 Failed"

    # Test 3: Back-to-back touching mountains sharing valley [1, 3, 1, 4, 5, 2, 1] -> len 5 ([1, 4, 5, 2, 1])
    assert solver.longestMountain([1, 3, 1, 4, 5, 2, 1]) == 5, "Test 3 Failed"

    # Test 4: Monotonic strictly increasing
    assert solver.longestMountain([1, 2, 3, 4]) == 0, "Test 4 Failed"

    print("All tests passed for LeetCode 845: Longest Mountain in Array!")


if __name__ == "__main__":
    main()
