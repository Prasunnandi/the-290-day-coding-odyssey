/**
 * LeetCode 1208: Get Equal Substrings Within Budget
 * Difficulty: Medium
 * Topic: Sliding Window & String
 *
 * Pattern: On-the-Fly ASCII Transformation Budget Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int equalSubstring(String s, String t, int maxCost) {
        int left = 0;
        int currCost = 0;
        int maxLen = 0;

        for (int right = 0; right < s.length(); right++) {
            currCost += Math.abs(s.charAt(right) - t.charAt(right));

            while (currCost > maxCost) {
                currCost -= Math.abs(s.charAt(left) - t.charAt(left));
                left++;
            }

            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.equalSubstring("abcd", "bcdf", 3) == 3 : "Test 1 Failed";
        assert solver.equalSubstring("abcd", "cdef", 3) == 1 : "Test 2 Failed";
        assert solver.equalSubstring("abcd", "acde", 0) == 1 : "Test 3 Failed";
        assert solver.equalSubstring("az", "za", 2) == 0 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1208!");
    }
}
