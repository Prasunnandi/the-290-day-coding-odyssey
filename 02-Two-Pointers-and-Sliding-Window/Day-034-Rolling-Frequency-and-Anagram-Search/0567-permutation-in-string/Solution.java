/**
 * LeetCode 567: Permutation in String
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Fixed-Size Frequency Window with O(1) Match Counter
 * Time Complexity: O(|s1| + |s2|)
 * Space Complexity: O(1)
 */

public class Solution {

    public boolean checkInclusion(String s1, String s2) {
        int len1 = s1.length();
        int len2 = s2.length();
        if (len1 > len2) {
            return false;
        }

        int[] s1Count = new int[26];
        int[] winCount = new int[26];

        for (int i = 0; i < len1; i++) {
            s1Count[s1.charAt(i) - 'a']++;
            winCount[s2.charAt(i) - 'a']++;
        }

        int matches = 0;
        for (int i = 0; i < 26; i++) {
            if (s1Count[i] == winCount[i]) {
                matches++;
            }
        }
        if (matches == 26) return true;

        for (int i = len1; i < len2; i++) {
            int inIdx = s2.charAt(i) - 'a';
            winCount[inIdx]++;
            if (winCount[inIdx] == s1Count[inIdx]) {
                matches++;
            } else if (winCount[inIdx] == s1Count[inIdx] + 1) {
                matches--;
            }

            int outIdx = s2.charAt(i - len1) - 'a';
            winCount[outIdx]--;
            if (winCount[outIdx] == s1Count[outIdx]) {
                matches++;
            } else if (winCount[outIdx] == s1Count[outIdx] - 1) {
                matches--;
            }

            if (matches == 26) {
                return true;
            }
        }

        return false;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.checkInclusion("ab", "eidbaooo") : "Test 1 Failed";
        assert !solver.checkInclusion("ab", "eidboaoo") : "Test 2 Failed";
        assert solver.checkInclusion("adc", "dcda") : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 567: Permutation in String!");
    }
}
