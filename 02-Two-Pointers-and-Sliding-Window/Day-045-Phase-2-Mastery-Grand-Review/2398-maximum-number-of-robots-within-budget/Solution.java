/**
 * LeetCode 2398: Maximum Number of Robots Within Budget
 * Difficulty: Hard
 * Topic: Sliding Window, Monotonic Queue (Deque), Greedy
 *
 * Pattern: Monotonic Max Deque + Rolling Sum Window (64-bit long safe)
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.ArrayDeque;
import java.util.Deque;

public class Solution {

    public int maximumRobots(int[] chargeTimes, int[] runningCosts, long budget) {
        Deque<Integer> dq = new ArrayDeque<>();
        int left = 0;
        long runningSum = 0;
        int maxRobots = 0;

        for (int right = 0; right < chargeTimes.length; right++) {
            while (!dq.isEmpty() && chargeTimes[dq.peekLast()] <= chargeTimes[right]) {
                dq.pollLast();
            }
            dq.offerLast(right);

            runningSum += runningCosts[right];

            while (left <= right && (chargeTimes[dq.peekFirst()] + (long) (right - left + 1) * runningSum) > budget) {
                runningSum -= runningCosts[left];
                left++;
                if (dq.peekFirst() < left) {
                    dq.pollFirst();
                }
            }

            maxRobots = Math.max(maxRobots, right - left + 1);
        }

        return maxRobots;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maximumRobots(new int[]{3, 6, 1, 3, 4}, new int[]{2, 1, 3, 4, 5}, 25L) == 3 : "Test 1 Failed";
        assert solver.maximumRobots(new int[]{11, 12, 19}, new int[]{10, 8, 7}, 19L) == 0 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 2398!");
    }
}
