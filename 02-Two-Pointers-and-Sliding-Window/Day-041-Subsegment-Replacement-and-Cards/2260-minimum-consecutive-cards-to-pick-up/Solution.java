/**
 * LeetCode 2260: Minimum Consecutive Cards to Pick Up
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table
 *
 * Pattern: Nearest-Duplicate Index Hash Map
 * Time Complexity: O(N)
 * Space Complexity: O(U)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int minimumCardPickup(int[] cards) {
        Map<Integer, Integer> lastSeen = new HashMap<>();
        int minPickup = Integer.MAX_VALUE;

        for (int i = 0; i < cards.length; i++) {
            Integer prevIdx = lastSeen.get(cards[i]);
            if (prevIdx != null) {
                minPickup = Math.min(minPickup, i - prevIdx + 1);
            }
            lastSeen.put(cards[i], i);
        }

        return minPickup == Integer.MAX_VALUE ? -1 : minPickup;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.minimumCardPickup(new int[]{3, 4, 2, 3, 4, 7}) == 4 : "Test 1 Failed";
        assert solver.minimumCardPickup(new int[]{1, 0, 5, 3}) == -1 : "Test 2 Failed";
        assert solver.minimumCardPickup(new int[]{7, 7}) == 2 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 2260!");
    }
}
