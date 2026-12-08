/**
 * LeetCode 159: Longest Substring with At Most Two Distinct Characters
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Last-Seen Index Direct-Jump Optimization
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Collections;
import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int lengthOfLongestSubstringTwoDistinct(String s) {
        Map<Character, Integer> lastSeen = new HashMap<>();
        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < s.length(); right++) {
            lastSeen.put(s.charAt(right), right);

            if (lastSeen.size() > 2) {
                int evictIdx = Collections.min(lastSeen.values());
                lastSeen.remove(s.charAt(evictIdx));
                left = evictIdx + 1;
            }

            maxLen = Math.max(maxLen, right - left + 1);
        }

        return maxLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.lengthOfLongestSubstringTwoDistinct("eceba") == 3 : "Test 1 Failed";
        assert solver.lengthOfLongestSubstringTwoDistinct("ccaabbb") == 5 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 159!");
    }
}
