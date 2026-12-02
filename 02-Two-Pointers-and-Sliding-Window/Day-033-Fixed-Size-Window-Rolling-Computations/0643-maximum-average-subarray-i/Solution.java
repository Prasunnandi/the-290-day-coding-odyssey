/**
 * LeetCode 643: Maximum Average Subarray I
 * Difficulty: Easy
 * Topic: Sliding Window & Arrays
 *
 * Pattern: Fixed-K Rolling Window Sum
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public double findMaxAverage(int[] nums, int k) {
        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += nums[i];
        }

        long maxSum = windowSum;
        for (int i = k; i < nums.length; i++) {
            windowSum += nums[i] - nums[i - k];
            if (windowSum > maxSum) {
                maxSum = windowSum;
            }
        }

        return (double) maxSum / k;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert Math.abs(solver.findMaxAverage(new int[]{1, 12, -5, -6, 50, 3}, 4) - 12.75) < 1e-5 : "Test 1 Failed";
        assert Math.abs(solver.findMaxAverage(new int[]{5}, 1) - 5.0) < 1e-5 : "Test 2 Failed";
        assert Math.abs(solver.findMaxAverage(new int[]{-1, -5, -2, -8}, 2) - (-3.0)) < 1e-5 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 643: Maximum Average Subarray I!");
    }
}
