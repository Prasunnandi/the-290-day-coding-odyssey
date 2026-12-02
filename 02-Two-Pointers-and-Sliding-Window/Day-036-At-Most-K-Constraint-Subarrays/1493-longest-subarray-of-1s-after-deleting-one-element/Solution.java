/**
 * LeetCode 1493: Longest Subarray of 1's After Deleting One Element
 * Difficulty: Medium
 * Topic: Sliding Window, Dynamic Programming, Arrays
 *
 * Pattern: At-Most-1-Zero Mandatory Deletion Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int longestSubarray(int[] nums) {
        int left = 0;
        int zeros = 0;
        int maxLen = 0;

        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) {
                zeros++;
            }

            while (zeros > 1) {
                if (nums[left] == 0) {
                    zeros--;
                }
                left++;
            }

            // Deduct 1 element for mandatory deletion -> right - left
            maxLen = Math.max(maxLen, right - left);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.longestSubarray(new int[]{1, 1, 0, 1}) == 3 : "Test 1 Failed";
        assert solver.longestSubarray(new int[]{0, 1, 1, 1, 0, 1, 1, 0, 1}) == 5 : "Test 2 Failed";
        assert solver.longestSubarray(new int[]{1, 1, 1}) == 2 : "Test 3 Failed";
        assert solver.longestSubarray(new int[]{0, 0, 0}) == 0 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1493!");
    }
}
