/**
 * LeetCode 1456: Maximum Number of Vowels in a Substring of Given Length
 * Difficulty: Medium
 * Topic: Sliding Window & String
 *
 * Pattern: Boolean Characteristic Rolling Window + Early Exit
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    public int maxVowels(String s, int k) {
        int currVowels = 0;
        for (int i = 0; i < k; i++) {
            if (isVowel(s.charAt(i))) {
                currVowels++;
            }
        }

        int maxVowels = currVowels;
        if (maxVowels == k) return k;

        for (int i = k; i < s.length(); i++) {
            if (isVowel(s.charAt(i))) {
                currVowels++;
            }
            if (isVowel(s.charAt(i - k))) {
                currVowels--;
            }
            if (currVowels > maxVowels) {
                maxVowels = currVowels;
                if (maxVowels == k) return k;
            }
        }

        return maxVowels;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxVowels("abciiidef", 3) == 3 : "Test 1 Failed";
        assert solver.maxVowels("aeiou", 2) == 2 : "Test 2 Failed";
        assert solver.maxVowels("leetcode", 3) == 2 : "Test 3 Failed";
        assert solver.maxVowels("rhythms", 4) == 0 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1456: Max Vowels!");
    }
}
