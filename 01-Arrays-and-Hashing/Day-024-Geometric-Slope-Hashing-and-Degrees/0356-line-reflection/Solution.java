/**
 * LeetCode 356: Line Reflection
 * Difficulty: Medium
 * Topic: Arrays, Hash Table, Math, Geometry
 *
 * Pattern: Dual-Coordinate Reflection Set Invariant
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.HashSet;
import java.util.Set;

public class Solution {

    public boolean isReflected(int[][] points) {
        if (points == null || points.length <= 1) {
            return true;
        }

        Set<Long> pointSet = new HashSet<>();
        int minX = Integer.MAX_VALUE;
        int maxX = Integer.MIN_VALUE;

        for (int[] pt : points) {
            int x = pt[0];
            int y = pt[1];
            if (x < minX) minX = x;
            if (x > maxX) maxX = x;
            // Pack (x, y) into 64-bit integer
            long key = (((long) x) << 32) | (y & 0xFFFFFFFFL);
            pointSet.add(key);
        }

        long targetSum = (long) minX + maxX;

        for (int[] pt : points) {
            int x = pt[0];
            int y = pt[1];
            long reflectedX = targetSum - x;
            long reflectedKey = (reflectedX << 32) | (y & 0xFFFFFFFFL);

            if (!pointSet.contains(reflectedKey)) {
                return false;
            }
        }

        return true;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] pts1 = {{1, 1}, {-1, 1}};
        assert solver.isReflected(pts1) : "Test 1 Failed";

        int[][] pts2 = {{1, 1}, {-1, -1}};
        assert !solver.isReflected(pts2) : "Test 2 Failed";

        int[][] pts3 = {{1, 1}, {1, 1}, {-1, 1}};
        assert solver.isReflected(pts3) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 356: Line Reflection!");
    }
}
