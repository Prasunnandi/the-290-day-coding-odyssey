/**
 * LeetCode 30: Substring with Concatenation of All Words
 * Difficulty: Hard
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Modulo-Offset Word-Stride Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(M)
 */

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Solution {

    public List<Integer> findSubstring(String s, String[] words) {
        List<Integer> result = new ArrayList<>();
        if (s == null || words == null || words.length == 0) {
            return result;
        }

        int wordLen = words[0].length();
        int numWords = words.length;
        int totalLen = wordLen * numWords;
        int n = s.length();

        if (n < totalLen) {
            return result;
        }

        Map<String, Integer> targetCounts = new HashMap<>();
        for (String w : words) {
            targetCounts.put(w, targetCounts.getOrDefault(w, 0) + 1);
        }

        for (int offset = 0; offset < wordLen; offset++) {
            int left = offset;
            int matched = 0;
            Map<String, Integer> currCounts = new HashMap<>();

            for (int right = offset; right <= n - wordLen; right += wordLen) {
                String word = s.substring(right, right + wordLen);

                if (!targetCounts.containsKey(word)) {
                    currCounts.clear();
                    matched = 0;
                    left = right + wordLen;
                } else {
                    currCounts.put(word, currCounts.getOrDefault(word, 0) + 1);
                    matched++;

                    while (currCounts.get(word) > targetCounts.get(word)) {
                        String leftWord = s.substring(left, left + wordLen);
                        currCounts.put(leftWord, currCounts.get(leftWord) - 1);
                        matched--;
                        left += wordLen;
                    }

                    if (matched == numWords) {
                        result.add(left);
                    }
                }
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        List<Integer> r1 = solver.findSubstring("barfoothefoobarman", new String[]{"foo", "bar"});
        Collections.sort(r1);
        assert r1.equals(List.of(0, 9)) : "Test 1 Failed";

        assert solver.findSubstring("wordgoodgoodgoodbestword", new String[]{"word", "good", "best", "word"}).isEmpty() : "Test 2 Failed";

        List<Integer> r3 = solver.findSubstring("barfoofoobarthefoobarman", new String[]{"bar", "foo", "the"});
        Collections.sort(r3);
        assert r3.equals(List.of(6, 9, 12)) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 30!");
    }
}
