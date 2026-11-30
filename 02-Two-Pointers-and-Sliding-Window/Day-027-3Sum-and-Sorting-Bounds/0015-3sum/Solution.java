/**
 * LeetCode 15: 3Sum
 * Difficulty: Medium
 * Topic: Two Pointers & Sorting
 *
 * Pattern: Sorted Triplet Two-Pointer Convergence with In-Place Deduplication
 * Time Complexity: O(N^2)
 * Space Complexity: O(1) auxiliary
 */

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Solution {

    public List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        List<List<Integer>> result = new ArrayList<>();
        int n = nums.length;

        for (int i = 0; i < n - 2; i++) {
            if (nums[i] > 0) break;
            if (i > 0 && nums[i] == nums[i - 1]) continue;

            int left = i + 1;
            int right = n - 1;

            while (left < right) {
                int sum = nums[i] + nums[left] + nums[right];

                if (sum < 0) {
                    left++;
                } else if (sum > 0) {
                    right--;
                } else {
                    result.add(Arrays.asList(nums[i], nums[left], nums[right]));
                    left++;
                    right--;

                    while (left < right && nums[left] == nums[left - 1]) left++;
                    while (left < right && nums[right] == nums[right + 1]) right--;
                }
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] t1 = {-1, 0, 1, 2, -1, -4};
        List<List<Integer>> r1 = solver.threeSum(t1);
        assert r1.size() == 2 : "Test 1 Failed";

        int[] t2 = {0, 0, 0};
        assert solver.threeSum(t2).size() == 1 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 15: 3Sum!");
    }
}
