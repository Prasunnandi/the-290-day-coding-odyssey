/**
 * LeetCode 334: Increasing Triplet Subsequence
 * Difficulty: Medium
 * Topic: Arrays & Greedy
 *
 * Pattern: Dual-Barrier Greedy State Machine
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public boolean increasingTriplet(int[] nums) {
        int first = Integer.MAX_VALUE;
        int second = Integer.MAX_VALUE;

        for (int num : nums) {
            if (num <= first) {
                first = num;
            } else if (num <= second) {
                second = num;
            } else {
                // num > second, and second has an antecedent smaller than it
                return true;
            }
        }

        return false;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.increasingTriplet(new int[]{1, 2, 3, 4, 5}) : "Test 1 Failed";
        assert !solver.increasingTriplet(new int[]{5, 4, 3, 2, 1}) : "Test 2 Failed";
        assert solver.increasingTriplet(new int[]{2, 1, 5, 0, 4, 6}) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 334: Increasing Triplet Subsequence!");
    }
}
