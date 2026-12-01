/**
 * LeetCode 27: Remove Element
 * Difficulty: Easy
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Opposite-Ends Sparse Swap Compaction (minimizes array writes)
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public int removeElement(int[] nums, int val) {
        int left = 0;
        int right = nums.length;

        while (left < right) {
            if (nums[left] == val) {
                nums[left] = nums[right - 1];
                right--;
            } else {
                left++;
            }
        }

        return right;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] nums1 = {3, 2, 2, 3};
        int k1 = solver.removeElement(nums1, 3);
        int[] res1 = Arrays.copyOf(nums1, k1);
        Arrays.sort(res1);
        assert k1 == 2 && Arrays.equals(res1, new int[]{2, 2}) : "Test 1 Failed";

        int[] nums2 = {0, 1, 2, 2, 3, 0, 4, 2};
        int k2 = solver.removeElement(nums2, 2);
        int[] res2 = Arrays.copyOf(nums2, k2);
        Arrays.sort(res2);
        assert k2 == 5 && Arrays.equals(res2, new int[]{0, 0, 1, 3, 4}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 27: Remove Element!");
    }
}
