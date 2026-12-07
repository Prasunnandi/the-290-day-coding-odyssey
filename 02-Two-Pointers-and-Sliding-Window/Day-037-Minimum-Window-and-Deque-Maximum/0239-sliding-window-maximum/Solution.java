/**
 * LeetCode 239: Sliding Window Maximum
 * Difficulty: Hard
 * Topic: Sliding Window, Monotonic Queue (Deque)
 *
 * Pattern: Monotonic Decreasing Index Deque
 * Time Complexity: O(N)
 * Space Complexity: O(k)
 */

import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Deque;

public class Solution {

    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] result = new int[n - k + 1];
        Deque<Integer> dq = new ArrayDeque<>();
        int write = 0;

        for (int i = 0; i < n; i++) {
            // 1. Remove front index expired from current window
            if (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }

            // 2. Drop all smaller or equal elements from back
            while (!dq.isEmpty() && nums[dq.peekLast()] <= nums[i]) {
                dq.pollLast();
            }

            dq.offerLast(i);

            if (i >= k - 1) {
                result[write++] = nums[dq.peekFirst()];
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] res1 = solver.maxSlidingWindow(new int[]{1, 3, -1, -3, 5, 3, 6, 7}, 3);
        assert Arrays.equals(res1, new int[]{3, 3, 5, 5, 6, 7}) : "Test 1 Failed";

        assert Arrays.equals(solver.maxSlidingWindow(new int[]{1}, 1), new int[]{1}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 239: Sliding Window Maximum!");
    }
}
