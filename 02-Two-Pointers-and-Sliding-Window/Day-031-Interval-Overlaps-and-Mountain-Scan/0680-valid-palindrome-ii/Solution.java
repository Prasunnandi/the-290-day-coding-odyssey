/**
 * LeetCode 680: Valid Palindrome II
 * Difficulty: Easy
 * Topic: Two Pointers & String
 *
 * Pattern: Convergent Mismatch Branch Validation (At Most 1 Deletion)
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    private boolean isPalindromeRange(String s, int left, int right) {
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) {
                return false;
            }
            left++;
            right--;
        }
        return true;
    }

    public boolean validPalindrome(String s) {
        int left = 0;
        int right = s.length() - 1;

        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) {
                return isPalindromeRange(s, left + 1, right) || isPalindromeRange(s, left, right - 1);
            }
            left++;
            right--;
        }

        return true;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.validPalindrome("aba") : "Test 1 Failed";
        assert solver.validPalindrome("abca") : "Test 2 Failed";
        assert !solver.validPalindrome("abc") : "Test 3 Failed";
        assert solver.validPalindrome("aguokepatgbnvfqmgmlcupuufxoohdfpgjdmysgvhmvffcnqxjjxqncffvmhvgsymdjgpfdhooxfuupuculmgmqfvnbgtapekouga") : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 680: Valid Palindrome II!");
    }
}
