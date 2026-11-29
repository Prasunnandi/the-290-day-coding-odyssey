/**
 * LeetCode 835: Image Overlap
 * Difficulty: Medium
 * Topic: Arrays & Hash Table
 *
 * Pattern: Coordinate Difference Vector Frequency Hashing
 * Time Complexity: O(L1 * L2 + N^2)
 * Space Complexity: O(L1 + L2)
 */

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Solution {

    public int largestOverlap(int[][] img1, int[][] img2) {
        int n = img1.length;
        List<int[]> ones1 = new ArrayList<>();
        List<int[]> ones2 = new ArrayList<>();

        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (img1[r][c] == 1) ones1.add(new int[]{r, c});
                if (img2[r][c] == 1) ones2.add(new int[]{r, c});
            }
        }

        if (ones1.isEmpty() || ones2.isEmpty()) {
            return 0;
        }

        Map<Integer, Integer> vectorCounts = new HashMap<>();
        int maxOverlap = 0;

        for (int[] p1 : ones1) {
            for (int[] p2 : ones2) {
                int dr = p1[0] - p2[0];
                int dc = p1[1] - p2[1];
                // Hash (dr, dc) into unique integer: dr in [-n+1, n-1], dc in [-n+1, n-1]
                int key = (dr + 100) * 1000 + (dc + 100);
                int count = vectorCounts.getOrDefault(key, 0) + 1;
                vectorCounts.put(key, count);
                if (count > maxOverlap) {
                    maxOverlap = count;
                }
            }
        }

        return maxOverlap;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] img1 = {
            {1, 1, 0},
            {0, 1, 0},
            {0, 1, 0}
        };
        int[][] img2 = {
            {0, 0, 0},
            {0, 1, 1},
            {0, 0, 1}
        };
        assert solver.largestOverlap(img1, img2) == 3 : "Test 1 Failed";

        assert solver.largestOverlap(new int[][]{{1}}, new int[][]{{1}}) == 1 : "Test 2 Failed";
        assert solver.largestOverlap(new int[][]{{0}}, new int[][]{{0}}) == 0 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 835: Image Overlap!");
    }
}
