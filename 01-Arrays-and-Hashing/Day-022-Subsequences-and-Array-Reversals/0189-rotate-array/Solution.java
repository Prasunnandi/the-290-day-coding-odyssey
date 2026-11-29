/**
 * LeetCode 189: Rotate Array
 * Difficulty: Medium
 * Topic: Arrays & Two Pointers
 *
 * Pattern: Three-Way In-Place Reversal Algorithm
 * Time Complexity: O(N)
 * Space Complexity: O(1) in-place
 */

import java.util.Arrays;

public class Solution {

    public void rotate(int[] nums, int k) {
        int n = nums.length;
        k = k % n;
        if (k == 0) return;

        // 1. Invert entire array
        reverse(nums, 0, n - 1);
        // 2. Invert first k elements
        reverse(nums, 0, k - 1);
        // 3. Invert remaining elements
        reverse(nums, k, n - 1);
    }

    private void reverse(int[] nums, int start, int end) {
        while (start < end) {
            int temp = nums[start];
            nums[start] = nums[end];
            nums[end] = temp;
            start++;
            end--;
        }
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] nums1 = {1, 2, 3, 4, 5, 6, 7};
        solver.rotate(nums1, 3);
        assert Arrays.equals(nums1, new int[]{5, 6, 7, 1, 2, 3, 4}) : "Test 1 Failed";

        int[] nums2 = {-1, -100, 3, 99};
        solver.rotate(nums2, 2);
        assert Arrays.equals(nums2, new int[]{3, 99, -1, -100}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 189: Rotate Array!");
    }
}
