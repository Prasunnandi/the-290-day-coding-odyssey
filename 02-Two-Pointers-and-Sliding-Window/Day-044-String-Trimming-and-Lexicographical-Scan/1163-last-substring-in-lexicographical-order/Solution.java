/**
 * LeetCode 1163: Last Substring in Lexicographical Order
 * Difficulty: Hard
 * Topic: Two Pointers & String
 *
 * Pattern: Duval Two-Pointer Suffix Dominance Elimination
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public String lastSubstring(String s) {
        int i = 0;
        int j = 1;
        int k = 0;
        int n = s.length();

        while (j + k < n) {
            if (s.charAt(i + k) == s.charAt(j + k)) {
                k++;
            } else if (s.charAt(i + k) < s.charAt(j + k)) {
                i = Math.max(i + k + 1, j);
                j = i + 1;
                k = 0;
            } else {
                j = j + k + 1;
                k = 0;
            }
        }

        return s.substring(i);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.lastSubstring("abab").equals("bab") : "Test 1 Failed";
        assert solver.lastSubstring("leetcode").equals("tcode") : "Test 2 Failed";
        assert solver.lastSubstring("cacacb").equals("cb") : "Test 3 Failed";
        assert solver.lastSubstring("aaaaaa").equals("aaaaaa") : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1163!");
    }
}
