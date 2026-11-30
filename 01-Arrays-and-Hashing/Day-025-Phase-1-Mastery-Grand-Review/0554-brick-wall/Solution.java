/**
 * LeetCode 554: Brick Wall
 * Difficulty: Medium
 * Topic: Arrays & Hash Table
 *
 * Pattern: Prefix Sum Gap Alignment Hashing
 * Time Complexity: O(Total Bricks)
 * Space Complexity: O(W)
 */

import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Solution {

    public int leastBricks(List<List<Integer>> wall) {
        Map<Integer, Integer> gapCounts = new HashMap<>();
        int totalRows = wall.size();
        int maxGaps = 0;

        for (List<Integer> row : wall) {
            int runningSum = 0;
            int n = row.size();
            // Do not include the rightmost boundary
            for (int i = 0; i < n - 1; i++) {
                runningSum += row.get(i);
                int count = gapCounts.getOrDefault(runningSum, 0) + 1;
                gapCounts.put(runningSum, count);
                if (count > maxGaps) {
                    maxGaps = count;
                }
            }
        }

        return totalRows - maxGaps;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        List<List<Integer>> wall1 = List.of(
            List.of(1, 2, 2, 1),
            List.of(3, 1, 2),
            List.of(1, 3, 2),
            List.of(2, 4),
            List.of(3, 1, 2),
            List.of(1, 3, 1, 1)
        );
        assert solver.leastBricks(wall1) == 2 : "Test 1 Failed";

        List<List<Integer>> wall2 = List.of(List.of(1), List.of(1), List.of(1));
        assert solver.leastBricks(wall2) == 3 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 554: Brick Wall!");
    }
}
