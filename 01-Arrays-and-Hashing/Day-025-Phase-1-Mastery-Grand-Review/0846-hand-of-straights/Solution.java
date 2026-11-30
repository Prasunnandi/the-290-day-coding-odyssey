/**
 * LeetCode 846: Hand of Straights
 * Difficulty: Medium
 * Topic: Arrays, Hash Table, Greedy, Sorting
 *
 * Pattern: Monotonic Greedy Sequence Frequency Elimination
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */

import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public class Solution {

    public boolean isNStraightHand(int[] hand, int groupSize) {
        int n = hand.length;
        if (n % groupSize != 0) {
            return false;
        }

        Arrays.sort(hand);
        Map<Integer, Integer> counts = new HashMap<>();
        for (int card : hand) {
            counts.put(card, counts.getOrDefault(card, 0) + 1);
        }

        for (int card : hand) {
            int currentFreq = counts.getOrDefault(card, 0);
            if (currentFreq == 0) continue;

            // Must form group starting at card
            for (int i = 0; i < groupSize; i++) {
                int target = card + i;
                int targetFreq = counts.getOrDefault(target, 0);
                if (targetFreq < currentFreq) {
                    return false;
                }
                counts.put(target, targetFreq - currentFreq);
            }
        }

        return true;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] h1 = {1, 2, 3, 6, 2, 3, 4, 7, 8};
        assert solver.isNStraightHand(h1, 3) : "Test 1 Failed";

        int[] h2 = {1, 2, 3, 4, 5};
        assert !solver.isNStraightHand(h2, 4) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 846: Hand of Straights!");
    }
}
