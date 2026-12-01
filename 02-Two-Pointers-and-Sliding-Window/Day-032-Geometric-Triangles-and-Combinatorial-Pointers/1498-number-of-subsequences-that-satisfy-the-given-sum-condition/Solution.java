/**
 * LeetCode 1498: Number of Subsequences That Satisfy the Given Sum Condition
 * Difficulty: Medium
 * Topic: Two Pointers, Binary Exponentiation, Sorting
 *
 * Pattern: Sorted Two-Pointer Window Exponential Accumulation
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */

import java.util.Arrays;

public class Solution {

    public int numSubseq(int[] nums, int target) {
        final int MOD = 1_000_000_007;
        int n = nums.length;
        Arrays.sort(nums);

        int[] pow2 = new int[n];
        pow2[0] = 1;
        for (int i = 1; i < n; i++) {
            pow2[i] = (pow2[i - 1] * 2) % MOD;
        }

        int left = 0;
        int right = n - 1;
        int total = 0;

        while (left <= right) {
            if (nums[left] + nums[right] <= target) {
                total = (total + pow2[right - left]) % MOD;
                left++;
            } else {
                right--;
            }
        }

        return total;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numSubseq(new int[]{3, 5, 6, 7}, 9) == 4 : "Test 1 Failed";
        assert solver.numSubseq(new int[]{3, 3, 6, 8}, 10) == 6 : "Test 2 Failed";
        assert solver.numSubseq(new int[]{2, 3, 3, 4, 6, 7}, 12) == 61 : "Test 3 Failed";
        assert solver.numSubseq(new int[]{5, 6, 7}, 5) == 0 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1498: Number of Subsequences That Satisfy the Given Sum Condition!");
    }
}
