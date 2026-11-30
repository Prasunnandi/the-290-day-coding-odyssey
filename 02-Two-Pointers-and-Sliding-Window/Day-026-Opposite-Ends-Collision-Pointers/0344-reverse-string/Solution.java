/**
 * LeetCode 344: Reverse String
 * Difficulty: Easy
 * Topic: Two Pointers & String
 *
 * Pattern: In-Place Symmetrical Element Swapping
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.Arrays;

public class Solution {

    public void reverseString(char[] s) {
        int left = 0;
        int right = s.length - 1;

        while (left < right) {
            char temp = s[left];
            s[left] = s[right];
            s[right] = temp;
            left++;
            right--;
        }
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        char[] s1 = {'h', 'e', 'l', 'l', 'o'};
        solver.reverseString(s1);
        assert Arrays.equals(s1, new char[]{'o', 'l', 'l', 'e', 'h'}) : "Test 1 Failed";

        char[] s2 = {'H', 'a', 'n', 'n', 'a', 'h'};
        solver.reverseString(s2);
        assert Arrays.equals(s2, new char[]{'h', 'a', 'n', 'n', 'a', 'H'}) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 344: Reverse String!");
    }
}
