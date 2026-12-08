/**
 * LeetCode 395: Longest Substring with At Least K Repeating Characters
 * Difficulty: Medium
 * Topic: Sliding Window, Divide and Conquer, String
 *
 * Pattern: Fixed-Unique-Cardinality Sliding Window Enumeration
 * Time Complexity: O(26 * N) = O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int longestSubstring(String s, int k) {
        if (k <= 1) return s.length();
        if (k > s.length()) return 0;

        boolean[] present = new boolean[26];
        int maxUnique = 0;
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (!present[idx]) {
                present[idx] = true;
                maxUnique++;
            }
        }

        int bestLen = 0;

        for (int targetUnique = 1; targetUnique <= maxUnique; targetUnique++) {
            int[] counts = new int[26];
            int left = 0;
            int uniqueInWin = 0;
            int atLeastK = 0;

            for (int right = 0; right < s.length(); right++) {
                int idx = s.charAt(right) - 'a';
                if (counts[idx] == 0) {
                    uniqueInWin++;
                }
                counts[idx]++;
                if (counts[idx] == k) {
                    atLeastK++;
                }

                while (uniqueInWin > targetUnique) {
                    int leftIdx = s.charAt(left) - 'a';
                    if (counts[leftIdx] == k) {
                        atLeastK--;
                    }
                    counts[leftIdx]--;
                    if (counts[leftIdx] == 0) {
                        uniqueInWin--;
                    }
                    left++;
                }

                if (uniqueInWin == targetUnique && uniqueInWin == atLeastK) {
                    bestLen = Math.max(bestLen, right - left + 1);
                }
            }
        }

        return bestLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.longestSubstring("aaabb", 3) == 3 : "Test 1 Failed";
        assert solver.longestSubstring("ababbc", 2) == 5 : "Test 2 Failed";
        assert solver.longestSubstring("abcdefg", 2) == 0 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 395!");
    }
}
