/**
 * LeetCode 792: Number of Matching Subsequences
 * Difficulty: Medium
 * Topic: Two Pointers, Hash Table, String
 *
 * Pattern: Next-Character Waiting Buckets (Parallel State Pointers)
 * Time Complexity: O(|s| + Sum(|w|))
 * Space Complexity: O(|words|)
 */

import java.util.ArrayList;
import java.util.List;

public class Solution {

    public int numMatchingSubseq(String s, String[] words) {
        @SuppressWarnings("unchecked")
        List<int[]>[] buckets = new ArrayList[26];
        for (int i = 0; i < 26; i++) {
            buckets[i] = new ArrayList<>();
        }

        // Store {wordIdx, charPos} pairs indexed by awaited char
        for (int i = 0; i < words.length; i++) {
            buckets[words[i].charAt(0) - 'a'].add(new int[]{i, 0});
        }

        int matchedCount = 0;

        for (int i = 0; i < s.length(); i++) {
            int bucketIdx = s.charAt(i) - 'a';
            List<int[]> waiting = buckets[bucketIdx];
            buckets[bucketIdx] = new ArrayList<>();

            for (int[] state : waiting) {
                int wordIdx = state[0];
                int nextPos = state[1] + 1;

                if (nextPos == words[wordIdx].length()) {
                    matchedCount++;
                } else {
                    state[1] = nextPos;
                    buckets[words[wordIdx].charAt(nextPos) - 'a'].add(state);
                }
            }
        }

        return matchedCount;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numMatchingSubseq("abcde", new String[]{"a", "bb", "acd", "ace"}) == 3 : "Test 1 Failed";
        assert solver.numMatchingSubseq("dsahjpjauf", new String[]{"ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"}) == 2 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 792!");
    }
}
