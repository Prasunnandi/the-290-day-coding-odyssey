/**
 * LeetCode 149: Max Points on a Line
 * Difficulty: Hard
 * Topic: Geometry, Math, Hash Table
 *
 * Pattern: Coprime Rational Slope Vector Hashing
 * Time Complexity: O(N^2 log(range))
 * Space Complexity: O(N)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int maxPoints(int[][] points) {
        int n = points.length;
        if (n <= 2) {
            return n;
        }

        int maxCollinear = 1;

        for (int i = 0; i < n; i++) {
            Map<Long, Integer> slopes = new HashMap<>();
            int x1 = points[i][0];
            int y1 = points[i][1];

            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - x1;
                int dy = points[j][1] - y1;

                int g = gcd(Math.abs(dx), Math.abs(dy));
                dx /= g;
                dy /= g;

                // Canonical sign orientation
                if (dx < 0 || (dx == 0 && dy < 0)) {
                    dx = -dx;
                    dy = -dy;
                }

                // Pack (dx, dy) into 64-bit long key
                long key = (((long) dx) << 32) | (dy & 0xFFFFFFFFL);
                int count = slopes.getOrDefault(key, 0) + 1;
                slopes.put(key, count);

                if (count + 1 > maxCollinear) {
                    maxCollinear = count + 1;
                }
            }
        }

        return maxCollinear;
    }

    private int gcd(int a, int b) {
        while (b != 0) {
            int temp = b;
            b = a % b;
            a = temp;
        }
        return a;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] pts1 = {{1, 1}, {2, 2}, {3, 3}};
        assert solver.maxPoints(pts1) == 3 : "Test 1 Failed";

        int[][] pts2 = {{1, 1}, {3, 2}, {5, 3}, {4, 1}, {2, 3}, {1, 4}};
        assert solver.maxPoints(pts2) == 4 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 149: Max Points on a Line!");
    }
}
