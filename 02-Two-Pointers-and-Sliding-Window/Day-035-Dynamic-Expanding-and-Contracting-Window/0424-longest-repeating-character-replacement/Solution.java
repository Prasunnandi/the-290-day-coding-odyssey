/**
 * LeetCode 424: Longest Repeating Character Replacement
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Non-Shrinking Monotonic Max-Frequency Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int characterReplacement(String s, int k) {
        int[] freq = new int[26];
        int left = 0;
        int maxFreq = 0;

        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'A';
            freq[idx]++;
            if (freq[idx] > maxFreq) {
                maxFreq = freq[idx];
            }

            // Slide window forward without shrinking below max known valid width
            if ((right - left + 1) - maxFreq > k) {
                freq[s.charAt(left) - 'A']--;
                left++;
            }
        }

        return s.length() - left;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.characterReplacement("ABAB", 2) == 4 : "Test 1 Failed";
        assert solver.characterReplacement("AABABBA", 1) == 4 : "Test 2 Failed";
        assert solver.characterReplacement("AAABBBCC", 0) == 3 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 424!");
    }
}
