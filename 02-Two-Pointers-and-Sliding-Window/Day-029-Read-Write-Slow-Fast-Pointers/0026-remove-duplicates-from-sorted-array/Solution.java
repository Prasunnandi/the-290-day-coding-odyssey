/**
 * LeetCode 26: Remove Duplicates from Sorted Array
 * Difficulty: Easy
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Slow/Fast Read-Write Uniqueness Invariant
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public int removeDuplicates(int[] nums) {
        if (nums == null || nums.length == 0) {
            return 0;
        }

        // Index 0 is always unique; start writing subsequent uniques at index 1
        int write = 1;

        for (int read = 1; read < nums.length; read++) {
            if (nums[read] != nums[write - 1]) {
                nums[write] = nums[read];
                write++;
            }
        }

        return write;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] nums1 = {1, 1, 2};
        int k1 = solver.removeDuplicates(nums1);
        assert k1 == 2 && Arrays.equals(Arrays.copyOf(nums1, k1), new int[]{1, 2}) : "Test 1 Failed";

        int[] nums2 = {0, 0, 1, 1, 1, 2, 2, 3, 3, 4};
        int k2 = solver.removeDuplicates(nums2);
        assert k2 == 5 && Arrays.equals(Arrays.copyOf(nums2, k2), new int[]{0, 1, 2, 3, 4}) : "Test 2 Failed";

        int[] nums3 = {42};
        assert solver.removeDuplicates(nums3) == 1 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 26: Remove Duplicates from Sorted Array!");
    }
}
