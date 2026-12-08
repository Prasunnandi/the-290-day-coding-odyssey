/**
 * LeetCode 340: Longest Substring with At Most K Distinct Characters
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Map-Bounded Distinct-Character Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(k)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int lengthOfLongestSubstringKDistinct(String s, int k) {
        if (k == 0 || s == null || s.isEmpty()) {
            return 0;
        }

        Map<Character, Integer> freq = new HashMap<>();
        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            freq.put(ch, freq.getOrDefault(ch, 0) + 1);

            while (freq.size() > k) {
                char leftCh = s.charAt(left);
                int updated = freq.get(leftCh) - 1;
                if (updated == 0) {
                    freq.remove(leftCh);
                } else {
                    freq.put(leftCh, updated);
                }
                left++;
            }

            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.lengthOfLongestSubstringKDistinct("eceba", 2) == 3 : "Test 1 Failed";
        assert solver.lengthOfLongestSubstringKDistinct("aa", 1) == 2 : "Test 2 Failed";
        assert solver.lengthOfLongestSubstringKDistinct("aabbcc", 0) == 0 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 340!");
    }
}
