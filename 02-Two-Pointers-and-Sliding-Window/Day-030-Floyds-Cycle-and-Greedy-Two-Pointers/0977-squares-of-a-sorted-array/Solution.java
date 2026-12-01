/**
 * LeetCode 977: Squares of a Sorted Array
 * Difficulty: Easy
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Reverse-Fill Magnitude Comparison Pointers
 * Time Complexity: O(N)
 * Space Complexity: O(N) output array
 */

import java.util.Arrays;

public class Solution {

    public int[] sortedSquares(int[] nums) {
        int n = nums.length;
        int[] result = new int[n];
        int left = 0;
        int right = n - 1;
        int write = n - 1;

        while (left <= right) {
            int leftSq = nums[left] * nums[left];
            int rightSq = nums[right] * nums[right];

            if (leftSq > rightSq) {
                result[write] = leftSq;
                left++;
            } else {
                result[write] = rightSq;
                right--;
            }
            write--;
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert Arrays.equals(solver.sortedSquares(new int[]{-4, -1, 0, 3, 10}), new int[]{0, 1, 9, 16, 100}) : "Test 1 Failed";
        assert Arrays.equals(solver.sortedSquares(new int[]{-7, -3, 2, 3, 11}), new int[]{4, 9, 9, 49, 121}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 977: Squares of a Sorted Array!");
    }
}
