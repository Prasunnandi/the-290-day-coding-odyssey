"""
LeetCode 220: Contains Duplicate III
Difficulty: Hard
Topic: Arrays, Hash Table, Sliding Window, Bucket Sort

Pattern: Bucket Division Value-Range Hashing
Time Complexity: O(N)
Space Complexity: O(k) sliding window buckets
"""

from typing import List


class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        """
        Determines whether there exist i != j with:
        abs(i - j) <= indexDiff and abs(nums[i] - nums[j]) <= valueDiff.
        Achieves O(N) linear time via bucket division.
        """
        if indexDiff <= 0 or valueDiff < 0:
            return False

        buckets = {}
        # Bucket width is valueDiff + 1 so that elements with diff <= valueDiff can fall in the same bucket
        width = valueDiff + 1

        for i, x in enumerate(nums):
            bucket_id = x // width

            # Case 1: Same bucket contains an element
            if bucket_id in buckets:
                return True

            # Case 2: Adjacent bucket below contains an element within valueDiff
            if (bucket_id - 1) in buckets and abs(x - buckets[bucket_id - 1]) <= valueDiff:
                return True

            # Case 3: Adjacent bucket above contains an element within valueDiff
            if (bucket_id + 1) in buckets and abs(x - buckets[bucket_id + 1]) <= valueDiff:
                return True

            # Insert current element into its bucket
            buckets[bucket_id] = x

            # Evict element outside sliding window indexDiff
            if i >= indexDiff:
                old_bucket_id = nums[i - indexDiff] // width
                del buckets[old_bucket_id]

        return False


def main():
    solver = Solution()

    # Test 1: nums = [1,2,3,1], indexDiff = 3, valueDiff = 0 -> True (nums[0] and nums[3])
    assert solver.containsNearbyAlmostDuplicate([1, 2, 3, 1], 3, 0) is True, "Test 1 Failed"

    # Test 2: nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3 -> False
    assert solver.containsNearbyAlmostDuplicate([1, 5, 9, 1, 5, 9], 2, 3) is False, "Test 2 Failed"

    # Test 3: negative numbers
    assert solver.containsNearbyAlmostDuplicate([-3, 3, -6], 2, 3) is True, "Test 3 Failed"

    # Test 4: single element
    assert solver.containsNearbyAlmostDuplicate([1], 1, 1) is False, "Test 4 Failed"

    print("All tests passed for LeetCode 220: Contains Duplicate III!")


if __name__ == "__main__":
    main()
