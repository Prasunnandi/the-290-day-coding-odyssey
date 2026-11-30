/**
 * LeetCode 125: Valid Palindrome
 * Difficulty: Easy
 * Topic: Two Pointers & String
 *
 * Pattern: Dual-Pointer Inward Filtered Convergence
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public boolean isPalindrome(String s) {
        int left = 0;
        int right = s.length() - 1;

        while (left < right) {
            while (left < right && !Character.isLetterOrDigit(s.charAt(left))) {
                left++;
            }
            while (left < right && !Character.isLetterOrDigit(s.charAt(right))) {
                right--;
            }

            if (Character.toLowerCase(s.charAt(left)) != Character.toLowerCase(s.charAt(right))) {
                return false;
            }

            left++;
            right--;
        }

        return true;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.isPalindrome("A man, a plan, a canal: Panama") : "Test 1 Failed";
        assert !solver.isPalindrome("race a car") : "Test 2 Failed";
        assert solver.isPalindrome("   ") : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 125: Valid Palindrome!");
    }
}
