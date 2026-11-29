/**
 * LeetCode 1351: Count Negative Numbers in a Sorted Matrix
 * Difficulty: Easy
 * Topic: Arrays, Matrix & Two Pointers
 *
 * Pattern: Staircase Monotonic Elimination
 * Time Complexity: O(M + N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int countNegatives(int[][] grid) {
        int m = grid.length;
        int n = grid[0].length;
        int row = m - 1;
        int col = 0;
        int count = 0;

        while (row >= 0 && col < n) {
            if (grid[row][col] < 0) {
                // If grid[row][col] < 0, all elements from col to n-1 in this row are negative
                count += (n - col);
                row--; // Move up to previous row
            } else {
                col++; // Move right to find smaller elements
            }
        }

        return count;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[][] grid1 = {
            {4, 3, 2, -1},
            {3, 2, 1, -1},
            {1, 1, -1, -2},
            {-1, -1, -2, -3}
        };
        assert solver.countNegatives(grid1) == 8 : "Test 1 Failed";

        int[][] grid2 = {
            {3, 2},
            {1, 0}
        };
        assert solver.countNegatives(grid2) == 0 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 1351: Count Negative Numbers in a Sorted Matrix!");
    }
}
