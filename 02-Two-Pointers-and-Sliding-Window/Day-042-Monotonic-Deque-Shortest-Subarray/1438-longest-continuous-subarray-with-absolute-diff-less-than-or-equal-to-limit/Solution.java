/**
 * LeetCode 1438: Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit
 * Difficulty: Medium
 * Topic: Sliding Window, Monotonic Queue (Deque)
 *
 * Pattern: Dual Decreasing-Max & Increasing-Min Deques
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.ArrayDeque;
import java.util.Deque;

public class Solution {

    public int longestSubarray(int[] nums, int limit) {
        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];

            while (!maxDq.isEmpty() && nums[maxDq.peekLast()] < val) {
                maxDq.pollLast();
            }
            maxDq.offerLast(right);

            while (!minDq.isEmpty() && nums[minDq.peekLast()] > val) {
                minDq.pollLast();
            }
            minDq.offerLast(right);

            while (nums[maxDq.peekFirst()] - nums[minDq.peekFirst()] > limit) {
                left++;
                if (maxDq.peekFirst() < left) {
                    maxDq.pollFirst();
                }
                if (minDq.peekFirst() < left) {
                    minDq.pollFirst();
                }
            }

            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.longestSubarray(new int[]{8, 2, 4, 7}, 4) == 2 : "Test 1 Failed";
        assert solver.longestSubarray(new int[]{10, 1, 2, 4, 7, 2}, 5) == 4 : "Test 2 Failed";
        assert solver.longestSubarray(new int[]{4, 2, 2, 2, 4, 4, 2, 2}, 0) == 3 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 1438!");
    }
}
