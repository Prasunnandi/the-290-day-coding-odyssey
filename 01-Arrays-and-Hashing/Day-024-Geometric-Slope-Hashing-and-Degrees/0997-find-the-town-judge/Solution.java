/**
 * LeetCode 997: Find the Town Judge
 * Difficulty: Easy
 * Topic: Arrays, Hash Table, Graph
 *
 * Pattern: Net Degree Balance Tabulation
 * Time Complexity: O(N + E)
 * Space Complexity: O(N)
 */

public class Solution {

    public int findJudge(int n, int[][] trust) {
        int[] netDegree = new int[n + 1];

        for (int[] edge : trust) {
            netDegree[edge[0]]--; // out-degree decreases balance
            netDegree[edge[1]]++; // in-degree increases balance
        }

        for (int person = 1; person <= n; person++) {
            if (netDegree[person] == n - 1) {
                return person;
            }
        }

        return -1;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.findJudge(2, new int[][]{{1, 2}}) == 2 : "Test 1 Failed";
        assert solver.findJudge(3, new int[][]{{1, 3}, {2, 3}}) == 3 : "Test 2 Failed";
        assert solver.findJudge(3, new int[][]{{1, 3}, {2, 3}, {3, 1}}) == -1 : "Test 3 Failed";
        assert solver.findJudge(1, new int[][]{}) == 1 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 997: Find the Town Judge!");
    }
}
