/**
 * LeetCode 1695: Maximum Erasure Value
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, Arrays
 *
 * Pattern: Uniqueness-Constrained Rolling Sum Window
 * Time Complexity: O(N)
 * Space Complexity: O(U)
 */

import java.util.HashSet;
import java.util.Set;

public class Solution {

    public int maximumUniqueSubarray(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        int left = 0;
        int currSum = 0;
        int maxSum = 0;

        for (int num : nums) {
            while (seen.contains(num)) {
                int leftVal = nums[left];
                seen.remove(leftVal);
                currSum -= leftVal;
                left++;
            }

            seen.add(num);
            currSum += num;
            if (currSum > maxSum) {
                maxSum = currSum;
            }
        }

        return maxSum;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maximumUniqueSubarray(new int[]{4, 2, 4, 5, 6}) == 17 : "Test 1 Failed";
        assert solver.maximumUniqueSubarray(new int[]{5, 2, 1, 2, 5, 2, 1, 2, 5}) == 8 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 1695!");
    }
}
