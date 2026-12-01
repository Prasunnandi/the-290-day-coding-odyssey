/**
 * LeetCode 986: Interval List Intersections
 * Difficulty: Medium
 * Topic: Two Pointers & Intervals
 *
 * Pattern: Lockstep Earliest-Endpoint Pointer Elimination
 * Time Complexity: O(M + N)
 * Space Complexity: O(1) auxiliary
 */

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Solution {

    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> result = new ArrayList<>();
        int i = 0, j = 0;

        while (i < firstList.length && j < secondList.length) {
            int lo = Math.max(firstList[i][0], secondList[j][0]);
            int hi = Math.min(firstList[i][1], secondList[j][1]);

            if (lo <= hi) {
                result.add(new int[]{lo, hi});
            }

            // Discard the interval ending earliest
            if (firstList[i][1] < secondList[j][1]) {
                i++;
            } else {
                j++;
            }
        }

        return result.toArray(new int[result.size()][]);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] a1 = {{0, 2}, {5, 10}, {13, 23}, {24, 25}};
        int[][] b1 = {{1, 5}, {8, 12}, {15, 24}, {25, 26}};
        int[][] exp1 = {{1, 2}, {5, 5}, {8, 10}, {15, 23}, {24, 24}, {25, 25}};
        assert Arrays.deepEquals(solver.intervalIntersection(a1, b1), exp1) : "Test 1 Failed";

        assert solver.intervalIntersection(new int[][]{{1, 3}}, new int[][]{}).length == 0 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 986: Interval List Intersections!");
    }
}
