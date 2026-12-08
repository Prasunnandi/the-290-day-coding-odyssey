/**
 * LeetCode 2958: Length of Longest Subarray With at Most K Frequency
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, Arrays
 *
 * Pattern: Single-Element Frequency Cap Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int maxSubarrayLength(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            freq.put(val, freq.getOrDefault(val, 0) + 1);

            while (freq.get(val) > k) {
                int leftVal = nums[left];
                freq.put(leftVal, freq.get(leftVal) - 1);
                left++;
            }

            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxSubarrayLength(new int[]{1, 2, 3, 1, 2, 3, 1, 2}, 2) == 6 : "Test 1 Failed";
        assert solver.maxSubarrayLength(new int[]{1, 2, 1, 2, 1, 2, 1, 2}, 1) == 2 : "Test 2 Failed";
        assert solver.maxSubarrayLength(new int[]{5, 5, 5, 5, 5, 5, 5}, 4) == 4 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 2958!");
    }
}
