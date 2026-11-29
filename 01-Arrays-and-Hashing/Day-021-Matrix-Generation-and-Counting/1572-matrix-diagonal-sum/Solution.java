/**
 * LeetCode 1572: Matrix Diagonal Sum
 * Difficulty: Easy
 * Topic: Arrays & Matrix Manipulation
 *
 * Pattern: Single-Pass Symmetric Diagonal Indexing
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int diagonalSum(int[][] mat) {
        int n = mat.length;
        int sum = 0;

        for (int i = 0; i < n; i++) {
            sum += mat[i][i];             // Primary diagonal
            sum += mat[i][n - 1 - i];     // Secondary diagonal
        }

        // Deduplicate intersection element if n is odd
        if (n % 2 == 1) {
            int mid = n / 2;
            sum -= mat[mid][mid];
        }

        return sum;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] mat1 = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };
        assert solver.diagonalSum(mat1) == 25 : "Test 1 Failed";

        int[][] mat2 = {
            {1, 1, 1, 1},
            {1, 1, 1, 1},
            {1, 1, 1, 1},
            {1, 1, 1, 1}
        };
        assert solver.diagonalSum(mat2) == 8 : "Test 2 Failed";

        int[][] mat3 = {{5}};
        assert solver.diagonalSum(mat3) == 5 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 1572: Matrix Diagonal Sum!");
    }
}
