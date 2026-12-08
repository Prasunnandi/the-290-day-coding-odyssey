/**
 * LeetCode 1750: Minimum Length of String After Deleting Similar Ends
 * Difficulty: Medium
 * Topic: Two Pointers & String
 *
 * Pattern: Converging Matching-Run Prefix/Suffix Trimming
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int minimumLength(String s) {
        int left = 0;
        int right = s.length() - 1;

        while (left < right && s.charAt(left) == s.charAt(right)) {
            char ch = s.charAt(left);
            while (left <= right && s.charAt(left) == ch) {
                left++;
            }
            while (right >= left && s.charAt(right) == ch) {
                right--;
            }
        }

        return right - left + 1;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.minimumLength("ca") == 2 : "Test 1 Failed";
        assert solver.minimumLength("cabaabac") == 0 : "Test 2 Failed";
        assert solver.minimumLength("aabccabba") == 3 : "Test 3 Failed";
        assert solver.minimumLength("a") == 1 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1750!");
    }
}
