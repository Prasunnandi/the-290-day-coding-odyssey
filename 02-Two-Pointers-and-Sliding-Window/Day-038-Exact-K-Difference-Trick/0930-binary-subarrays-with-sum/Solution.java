/**
 * LeetCode 930: Binary Subarrays With Sum
 * Difficulty: Medium
 * Topic: Sliding Window, Prefix Sum, Arrays
 *
 * Pattern: AtMost(goal) - AtMost(goal - 1) Binary Sum Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    private int atMostSum(int[] nums, int target) {
        if (target < 0) {
            return 0;
        }

        int left = 0;
        int currSum = 0;
        int total = 0;

        for (int right = 0; right < nums.length; right++) {
            currSum += nums[right];

            while (currSum > target) {
                currSum -= nums[left];
                left++;
            }

            total += right - left + 1;
        }

        return total;
    }

    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMostSum(nums, goal) - atMostSum(nums, goal - 1);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numSubarraysWithSum(new int[]{1, 0, 1, 0, 1}, 2) == 4 : "Test 1 Failed";
        assert solver.numSubarraysWithSum(new int[]{0, 0, 0, 0, 0}, 0) == 15 : "Test 2 Failed";
        assert solver.numSubarraysWithSum(new int[]{1, 0, 0, 1, 0}, 0) == 4 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 930!");
    }
}
