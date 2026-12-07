/**
 * LeetCode 1248: Count Number of Nice Subarrays
 * Difficulty: Medium
 * Topic: Sliding Window, Math, Prefix Sum
 *
 * Pattern: AtMost(K) - AtMost(K - 1) Parity Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    private int atMostOdds(int[] nums, int k) {
        if (k < 0) {
            return 0;
        }

        int left = 0;
        int odds = 0;
        int total = 0;

        for (int right = 0; right < nums.length; right++) {
            odds += (nums[right] & 1);

            while (odds > k) {
                odds -= (nums[left] & 1);
                left++;
            }

            total += right - left + 1;
        }

        return total;
    }

    public int numberOfSubarrays(int[] nums, int k) {
        return atMostOdds(nums, k) - atMostOdds(nums, k - 1);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numberOfSubarrays(new int[]{1, 1, 2, 1, 1}, 3) == 2 : "Test 1 Failed";
        assert solver.numberOfSubarrays(new int[]{2, 4, 6}, 1) == 0 : "Test 2 Failed";
        assert solver.numberOfSubarrays(new int[]{2, 2, 2, 1, 2, 2, 1, 2, 2, 2}, 2) == 16 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 1248!");
    }
}
