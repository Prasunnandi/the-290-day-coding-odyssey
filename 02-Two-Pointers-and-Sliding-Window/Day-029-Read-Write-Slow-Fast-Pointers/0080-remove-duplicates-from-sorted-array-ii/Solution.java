/**
 * LeetCode 80: Remove Duplicates from Sorted Array II
 * Difficulty: Medium
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Generalized K-Window Write-Lookback Invariant (k = 2)
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public int removeDuplicates(int[] nums) {
        final int maxAllowed = 2;
        int write = 0;

        for (int num : nums) {
            if (write < maxAllowed || num != nums[write - maxAllowed]) {
                nums[write] = num;
                write++;
            }
        }

        return write;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] nums1 = {1, 1, 1, 2, 2, 3};
        int k1 = solver.removeDuplicates(nums1);
        assert k1 == 5 && Arrays.equals(Arrays.copyOf(nums1, k1), new int[]{1, 1, 2, 2, 3}) : "Test 1 Failed";

        int[] nums2 = {0, 0, 1, 1, 1, 1, 2, 3, 3};
        int k2 = solver.removeDuplicates(nums2);
        assert k2 == 7 && Arrays.equals(Arrays.copyOf(nums2, k2), new int[]{0, 0, 1, 1, 2, 3, 3}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 80: Remove Duplicates from Sorted Array II!");
    }
}
