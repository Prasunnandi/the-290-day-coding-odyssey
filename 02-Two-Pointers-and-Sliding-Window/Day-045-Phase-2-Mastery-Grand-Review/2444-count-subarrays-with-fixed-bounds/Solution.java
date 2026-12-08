/**
 * LeetCode 2444: Count Subarrays With Fixed Bounds
 * Difficulty: Hard
 * Topic: Sliding Window, Arrays
 *
 * Pattern: Three-Barrier Position Tracking (64-bit long return)
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public long countSubarrays(int[] nums, int minK, int maxK) {
        int badIdx = -1;
        int lastMin = -1;
        int lastMax = -1;
        long total = 0;

        for (int i = 0; i < nums.length; i++) {
            int val = nums[i];
            if (val < minK || val > maxK) {
                badIdx = i;
            }
            if (val == minK) {
                lastMin = i;
            }
            if (val == maxK) {
                lastMax = i;
            }

            int validLimit = Math.min(lastMin, lastMax);
            if (validLimit > badIdx) {
                total += (validLimit - badIdx);
            }
        }

        return total;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.countSubarrays(new int[]{1, 3, 5, 2, 7, 5}, 1, 5) == 2L : "Test 1 Failed";
        assert solver.countSubarrays(new int[]{1, 1, 1, 1}, 1, 1) == 10L : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 2444!");
    }
}
