/**
 * LeetCode 259: 3Sum Smaller
 * Difficulty: Medium
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Monotonic Interval Cardinality Accumulation
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public int threeSumSmaller(int[] nums, int target) {
        Arrays.sort(nums);
        int n = nums.length;
        int count = 0;

        for (int i = 0; i < n - 2; i++) {
            int left = i + 1;
            int right = n - 1;

            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];

                if (sum < target) {
                    // All elements between left and right form valid triplets with i and left
                    count += (right - left);
                    left++;
                } else {
                    right--;
                }
            }
        }

        return count;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] t1 = {-2, 0, 1, 3};
        assert solver.threeSumSmaller(t1, 2) == 2 : "Test 1 Failed";

        int[] t2 = {};
        assert solver.threeSumSmaller(t2, 0) == 0 : "Test 2 Failed";

        int[] t3 = {3, 1, 0, -2};
        assert solver.threeSumSmaller(t3, 4) == 3 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 259: 3Sum Smaller!");
    }
}
