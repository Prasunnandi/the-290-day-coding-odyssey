/**
 * LeetCode 59: Spiral Matrix II
 * Difficulty: Medium
 * Topic: Arrays & Matrix Simulation
 *
 * Pattern: 4-Boundary Bounding Box Shrink
 * Time Complexity: O(N^2)
 * Space Complexity: O(1) auxiliary space (excluding result matrix)
 */

import java.util.Arrays;

public class Solution {

    public int[][] generateMatrix(int n) {
        int[][] matrix = new int[n][n];
        int top = 0, bottom = n - 1;
        int left = 0, right = n - 1;
        int val = 1;
        int maxVal = n * n;

        while (val <= maxVal) {
            // 1. Sweep right along top boundary
            for (int col = left; col <= right; col++) {
                matrix[top][col] = val++;
            }
            top++;

            // 2. Sweep down along right boundary
            for (int row = top; row <= bottom; row++) {
                matrix[row][right] = val++;
            }
            right--;

            // 3. Sweep left along bottom boundary
            if (top <= bottom) {
                for (int col = right; col >= left; col--) {
                    matrix[bottom][col] = val++;
                }
                bottom--;
            }

            // 4. Sweep up along left boundary
            if (left <= right) {
                for (int row = bottom; row >= top; row--) {
                    matrix[row][left] = val++;
                }
                left++;
            }
        }

        return matrix;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] res1 = solver.generateMatrix(3);
        int[][] exp1 = {
            {1, 2, 3},
            {8, 9, 4},
            {7, 6, 5}
        };
        assert Arrays.deepEquals(res1, exp1) : "Test 1 Failed";

        int[][] res2 = solver.generateMatrix(1);
        int[][] exp2 = {{1}};
        assert Arrays.deepEquals(res2, exp2) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 59: Spiral Matrix II!");
    }
}
