/**
 * LeetCode 76: Minimum Window Substring
 * Difficulty: Hard
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Frequency Satisfaction & Greedy Left Contraction (ASCII Array)
 * Time Complexity: O(|s| + |t|)
 * Space Complexity: O(1) fixed 128-entry ASCII frequency arrays
 */

public class Solution {

    public String minWindow(String s, String t) {
        if (s == null || t == null || t.length() > s.length() || t.isEmpty()) {
            return "";
        }

        int[] need = new int[128];
        int required = 0;
        for (int i = 0; i < t.length(); i++) {
            char c = t.charAt(i);
            if (need[c] == 0) {
                required++;
            }
            need[c]++;
        }

        int[] window = new int[128];
        int formed = 0;
        int left = 0;
        int bestLen = Integer.MAX_VALUE;
        int bestLeft = 0;

        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            window[c]++;
            if (need[c] > 0 && window[c] == need[c]) {
                formed++;
            }

            while (left <= right && formed == required) {
                int currLen = right - left + 1;
                if (currLen < bestLen) {
                    bestLen = currLen;
                    bestLeft = left;
                }

                char leftChar = s.charAt(left);
                window[leftChar]--;
                if (need[leftChar] > 0 && window[leftChar] < need[leftChar]) {
                    formed--;
                }
                left++;
            }
        }

        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestLeft, bestLeft + bestLen);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.minWindow("ADOBECODEBANC", "ABC").equals("BANC") : "Test 1 Failed";
        assert solver.minWindow("a", "a").equals("a") : "Test 2 Failed";
        assert solver.minWindow("a", "aa").equals("") : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 76: Minimum Window Substring!");
    }
}
