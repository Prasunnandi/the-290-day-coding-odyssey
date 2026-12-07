/**
 * LeetCode 1838: Frequency of the Most Frequent Element
 * Difficulty: Medium
 * Topic: Sliding Window, Sorting, Greedy
 *
 * Pattern: Sorted Target-Area Budget Sliding Window (64-bit safe)
 * Time Complexity: O(N log N)
 * Space Complexity: O(1) auxiliary
 */

import java.util.Arrays;

public class Solution {

    public int maxFrequency(int[] nums, int k) {
        Arrays.sort(nums);
        int left = 0;
        long currSum = 0;
        int maxFreq = 0;

        for (int right = 0; right < nums.length; right++) {
            long target = nums[right];
            currSum += target;

            // Cast to 64-bit long so target * width cannot overflow int
            while (target * (right - left + 1) - currSum > k) {
                currSum -= nums[left];
                left++;
            }

            maxFreq = Math.max(maxFreq, right - left + 1);
        }

        return maxFreq;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxFrequency(new int[]{1, 2, 4}, 5) == 3 : "Test 1 Failed";
        assert solver.maxFrequency(new int[]{1, 4, 8, 13}, 5) == 2 : "Test 2 Failed";
        assert solver.maxFrequency(new int[]{3, 9, 6}, 2) == 1 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 1838!");
    }
}
