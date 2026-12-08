/**
 * LeetCode 1499: Max Value of Equation
 * Difficulty: Hard
 * Topic: Sliding Window, Monotonic Queue (Deque), Math
 *
 * Pattern: Algebraic Term Separation + Monotonic Decreasing Deque
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.ArrayDeque;
import java.util.Deque;

public class Solution {

    public int findMaxValueOfEquation(int[][] points, int k) {
        Deque<Integer> dq = new ArrayDeque<>();
        int maxVal = Integer.MIN_VALUE;

        for (int j = 0; j < points.length; j++) {
            int xj = points[j][0];
            int yj = points[j][1];

            // 1. Pop front points outside x distance budget k
            while (!dq.isEmpty() && xj - points[dq.peekFirst()][0] > k) {
                dq.pollFirst();
            }

            // 2. Best y_i - x_i sits at dq.peekFirst()
            if (!dq.isEmpty()) {
                int i = dq.peekFirst();
                int cand = (xj + yj) + (points[i][1] - points[i][0]);
                if (cand > maxVal) {
                    maxVal = cand;
                }
            }

            // 3. Drop back points whose (y - x) <= (yj - xj)
            int currDiff = yj - xj;
            while (!dq.isEmpty() && (points[dq.peekLast()][1] - points[dq.peekLast()][0]) <= currDiff) {
                dq.pollLast();
            }

            dq.offerLast(j);
        }

        return maxVal;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.findMaxValueOfEquation(new int[][]{{1, 3}, {2, 0}, {5, 10}, {6, -10}}, 1) == 4 : "Test 1 Failed";
        assert solver.findMaxValueOfEquation(new int[][]{{0, 0}, {3, 0}, {9, 2}}, 3) == 3 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 1499!");
    }
}
