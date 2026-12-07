/**
 * LeetCode 992: Subarrays with K Different Integers
 * Difficulty: Hard
 * Topic: Sliding Window, Hash Table, Counting
 *
 * Pattern: Inclusion-Exclusion AtMost(K) - AtMost(K - 1)
 * Time Complexity: O(N)
 * Space Complexity: O(N) or O(K) frequency array/map
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    private int atMostKDistinct(int[] nums, int k) {
        if (k <= 0) {
            return 0;
        }

        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int count = 0;

        for (int right = 0; right < nums.length; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);

            while (freq.size() > k) {
                int leftNum = nums[left];
                int updated = freq.get(leftNum) - 1;
                if (updated == 0) {
                    freq.remove(leftNum);
                } else {
                    freq.put(leftNum, updated);
                }
                left++;
            }

            count += right - left + 1;
        }

        return count;
    }

    public int subarraysWithKDistinct(int[] nums, int k) {
        return atMostKDistinct(nums, k) - atMostKDistinct(nums, k - 1);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.subarraysWithKDistinct(new int[]{1, 2, 1, 2, 3}, 2) == 7 : "Test 1 Failed";
        assert solver.subarraysWithKDistinct(new int[]{1, 2, 1, 3, 4}, 3) == 3 : "Test 2 Failed";
        assert solver.subarraysWithKDistinct(new int[]{1, 1, 2, 2, 1}, 1) == 7 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 992!");
    }
}
