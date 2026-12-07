/**
 * LeetCode 2461: Maximum Sum of Distinct Subarrays With Length K
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, Arrays
 *
 * Pattern: Fixed-K Rolling Sum + Distinctness Map (64-bit long safe)
 * Time Complexity: O(N)
 * Space Complexity: O(k)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public long maximumSubarraySum(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        long currSum = 0;
        long maxSum = 0;

        for (int right = 0; right < nums.length; right++) {
            currSum += nums[right];
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);

            if (right >= k) {
                int outNum = nums[right - k];
                currSum -= outNum;
                int updated = freq.get(outNum) - 1;
                if (updated == 0) {
                    freq.remove(outNum);
                } else {
                    freq.put(outNum, updated);
                }
            }

            if (right >= k - 1 && freq.size() == k) {
                if (currSum > maxSum) {
                    maxSum = currSum;
                }
            }
        }

        return maxSum;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maximumSubarraySum(new int[]{1, 5, 4, 2, 9, 9, 9}, 3) == 15L : "Test 1 Failed";
        assert solver.maximumSubarraySum(new int[]{4, 4, 4}, 3) == 0L : "Test 2 Failed";
        assert solver.maximumSubarraySum(new int[]{1, 9, 2}, 1) == 9L : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 2461!");
    }
}
