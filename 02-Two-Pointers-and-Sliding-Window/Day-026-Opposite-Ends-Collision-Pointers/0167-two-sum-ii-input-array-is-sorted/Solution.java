/**
 * LeetCode 167: Two Sum II - Input Array Is Sorted
 * Difficulty: Medium
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Bilateral Monotonic Target Convergence
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public int[] twoSum(int[] numbers, int target) {
        int left = 0;
        int right = numbers.length - 1;

        while (left < right) {
            int sum = numbers[left] + numbers[right];

            if (sum == target) {
                return new int[]{left + 1, right + 1}; // 1-indexed output
            } else if (sum < target) {
                left++;
            } else {
                right--;
            }
        }

        return new int[0];
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert Arrays.equals(solver.twoSum(new int[]{2, 7, 11, 15}, 9), new int[]{1, 2}) : "Test 1 Failed";
        assert Arrays.equals(solver.twoSum(new int[]{2, 3, 4}, 6), new int[]{1, 3}) : "Test 2 Failed";
        assert Arrays.equals(solver.twoSum(new int[]{-1, 0}, -1), new int[]{1, 2}) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 167: Two Sum II - Input Array Is Sorted!");
    }
}
