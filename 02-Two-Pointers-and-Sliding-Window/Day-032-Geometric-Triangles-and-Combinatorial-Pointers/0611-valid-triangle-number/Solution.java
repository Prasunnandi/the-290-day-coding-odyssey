/**
 * LeetCode 611: Valid Triangle Number
 * Difficulty: Medium
 * Topic: Two Pointers, Geometry, Sorting
 *
 * Pattern: Largest-Side Anchored Two-Pointer Batch Count
 * Time Complexity: O(N^2)
 * Space Complexity: O(1) auxiliary
 */

import java.util.Arrays;

public class Solution {

    public int triangleNumber(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        int count = 0;

        for (int k = n - 1; k >= 2; k--) {
            int left = 0;
            int right = k - 1;

            while (left < right) {
                if (nums[left] + nums[right] > nums[k]) {
                    count += (right - left);
                    right--;
                } else {
                    left++;
                }
            }
        }

        return count;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.triangleNumber(new int[]{2, 2, 3, 4}) == 3 : "Test 1 Failed";
        assert solver.triangleNumber(new int[]{4, 2, 3, 4}) == 4 : "Test 2 Failed";
        assert solver.triangleNumber(new int[]{0, 1, 0, 1}) == 0 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 611: Valid Triangle Number!");
    }
}
