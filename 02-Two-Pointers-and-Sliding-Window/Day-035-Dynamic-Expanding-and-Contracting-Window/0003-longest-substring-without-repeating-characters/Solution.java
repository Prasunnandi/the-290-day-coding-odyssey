/**
 * LeetCode 3: Longest Substring Without Repeating Characters
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Jump-Pointer Last-Seen Index Window (ASCII Lookup Array)
 * Time Complexity: O(N)
 * Space Complexity: O(1) fixed 128-slot ASCII table
 */

import java.util.Arrays;

public class Solution {

    public int lengthOfLongestSubstring(String s) {
        int[] lastSeen = new int[128];
        Arrays.fill(lastSeen, -1);

        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            if (lastSeen[ch] >= left) {
                left = lastSeen[ch] + 1;
            }
            lastSeen[ch] = right;
            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.lengthOfLongestSubstring("abcabcbb") == 3 : "Test 1 Failed";
        assert solver.lengthOfLongestSubstring("bbbbb") == 1 : "Test 2 Failed";
        assert solver.lengthOfLongestSubstring("pwwkew") == 3 : "Test 3 Failed";
        assert solver.lengthOfLongestSubstring("abba") == 2 : "Test 4 Failed";
        assert solver.lengthOfLongestSubstring("") == 0 : "Test 5 Failed";

        System.out.println("All Java tests passed for LeetCode 3!");
    }
}
