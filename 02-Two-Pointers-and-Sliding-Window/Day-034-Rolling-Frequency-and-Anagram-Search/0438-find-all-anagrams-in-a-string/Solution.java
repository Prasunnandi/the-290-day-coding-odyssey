/**
 * LeetCode 438: Find All Anagrams in a String
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Fixed-Size Frequency Window + O(1) Match Indexing
 * Time Complexity: O(|s| + |p|)
 * Space Complexity: O(1) auxiliary space
 */

import java.util.ArrayList;
import java.util.List;

public class Solution {

    public List<Integer> findAnagrams(String s, String p) {
        List<Integer> result = new ArrayList<>();
        int n = s.length();
        int k = p.length();
        if (k > n) {
            return result;
        }

        int[] pCount = new int[26];
        int[] winCount = new int[26];

        for (int i = 0; i < k; i++) {
            pCount[p.charAt(i) - 'a']++;
            winCount[s.charAt(i) - 'a']++;
        }

        int matches = 0;
        for (int i = 0; i < 26; i++) {
            if (pCount[i] == winCount[i]) {
                matches++;
            }
        }
        if (matches == 26) {
            result.add(0);
        }

        for (int i = k; i < n; i++) {
            int inIdx = s.charAt(i) - 'a';
            winCount[inIdx]++;
            if (winCount[inIdx] == pCount[inIdx]) {
                matches++;
            } else if (winCount[inIdx] == pCount[inIdx] + 1) {
                matches--;
            }

            int outIdx = s.charAt(i - k) - 'a';
            winCount[outIdx]--;
            if (winCount[outIdx] == pCount[outIdx]) {
                matches++;
            } else if (winCount[outIdx] == pCount[outIdx] - 1) {
                matches--;
            }

            if (matches == 26) {
                result.add(i - k + 1);
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.findAnagrams("cbaebabacd", "abc").equals(List.of(0, 6)) : "Test 1 Failed";
        assert solver.findAnagrams("abab", "ab").equals(List.of(0, 1, 2)) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 438: Find All Anagrams!");
    }
}
