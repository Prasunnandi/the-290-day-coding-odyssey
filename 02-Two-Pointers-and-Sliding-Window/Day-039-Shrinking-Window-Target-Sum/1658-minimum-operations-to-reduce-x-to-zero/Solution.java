/**
 * LeetCode 1658: Minimum Operations to Reduce X to Zero
 * Difficulty: Medium
 * Topic: Sliding Window, Prefix Sum, Arrays
 *
 * Pattern: Complementary Middle Target-Sum Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int minOperations(int[] nums, int x) {
        long totalSum = 0;
        for (int num : nums) {
            totalSum += num;
        }

        long target = totalSum - x;
        int n = nums.length;
        if (target < 0) return -1;
        if (target == 0) return n;

        int left = 0;
        long currSum = 0;
        int maxMiddleLen = -1;

        for (int right = 0; right < n; right++) {
            currSum += nums[right];

            while (currSum > target && left <= right) {
                currSum -= nums[left];
                left++;
            }

            if (currSum == target) {
                maxMiddleLen = Math.max(maxMiddleLen, right - left + 1);
            }
        }

        return maxMiddleLen == -1 ? -1 : n - maxMiddleLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.minOperations(new int[]{1, 1, 4, 2, 3}, 5) == 2 : "Test 1 Failed";
        assert solver.minOperations(new int[]{5, 6, 7, 8, 9}, 4) == -1 : "Test 2 Failed";
        assert solver.minOperations(new int[]{3, 2, 20, 1, 1, 3}, 10) == 5 : "Test 3 Failed";
        assert solver.minOperations(new int[]{1, 2, 3}, 6) == 3 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1658!");
    }
}
