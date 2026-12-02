/**
 * LeetCode 1343: Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold
 * Difficulty: Medium
 * Topic: Sliding Window & Arrays
 *
 * Pattern: Fixed-K Rolling Sum with Integer Target Scaling
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int numOfSubarrays(int[] arr, int k, int threshold) {
        long targetSum = (long) k * threshold;
        long windowSum = 0;

        for (int i = 0; i < k; i++) {
            windowSum += arr[i];
        }

        int count = (windowSum >= targetSum) ? 1 : 0;

        for (int i = k; i < arr.length; i++) {
            windowSum += arr[i] - arr[i - k];
            if (windowSum >= targetSum) {
                count++;
            }
        }

        return count;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numOfSubarrays(new int[]{2, 2, 2, 2, 5, 5, 5, 8}, 3, 4) == 3 : "Test 1 Failed";
        assert solver.numOfSubarrays(new int[]{11, 13, 17, 23, 29, 31, 7, 5, 2, 3}, 3, 5) == 6 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 1343!");
    }
}
