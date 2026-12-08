/**
 * LeetCode 862: Shortest Subarray with Sum at Least K
 * Difficulty: Hard
 * Topic: Sliding Window, Prefix Sum, Monotonic Queue (Deque)
 *
 * Pattern: Monotonic Increasing Prefix-Sum Deque (64-bit long safe)
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.ArrayDeque;
import java.util.Deque;

public class Solution {

    public int shortestSubarray(int[] nums, int k) {
        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) {
            prefix[i + 1] = prefix[i] + nums[i];
        }

        Deque<Integer> dq = new ArrayDeque<>();
        int minLen = n + 1;

        for (int i = 0; i <= n; i++) {
            // 1. Pop valid front candidates (earliest i is always shortest for dq.peekFirst())
            while (!dq.isEmpty() && prefix[i] - prefix[dq.peekFirst()] >= k) {
                minLen = Math.min(minLen, i - dq.pollFirst());
            }

            // 2. Maintain strictly increasing prefix sums in deque
            while (!dq.isEmpty() && prefix[dq.peekLast()] >= prefix[i]) {
                dq.pollLast();
            }

            dq.offerLast(i);
        }

        return minLen > n ? -1 : minLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.shortestSubarray(new int[]{1}, 1) == 1 : "Test 1 Failed";
        assert solver.shortestSubarray(new int[]{1, 2}, 4) == -1 : "Test 2 Failed";
        assert solver.shortestSubarray(new int[]{2, -1, 2}, 3) == 3 : "Test 3 Failed";
        assert solver.shortestSubarray(new int[]{84, -37, 32, 40, 95}, 167) == 3 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 862!");
    }
}
