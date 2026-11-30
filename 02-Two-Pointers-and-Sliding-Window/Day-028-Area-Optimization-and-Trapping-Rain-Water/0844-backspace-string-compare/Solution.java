/**
 * LeetCode 844: Backspace String Compare
 * Difficulty: Easy
 * Topic: Two Pointers, String, Stack
 *
 * Pattern: Reverse Two-Pointer Active Character Scan
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */

public class Solution {

    public boolean backspaceCompare(String s, String t) {
        int i = s.length() - 1;
        int j = t.length() - 1;
        int skipS = 0;
        int skipT = 0;

        while (i >= 0 || j >= 0) {
            // Find active character in s
            while (i >= 0) {
                if (s.charAt(i) == '#') {
                    skipS++;
                    i--;
                } else if (skipS > 0) {
                    skipS--;
                    i--;
                } else {
                    break;
                }
            }

            // Find active character in t
            while (j >= 0) {
                if (t.charAt(j) == '#') {
                    skipT++;
                    j--;
                } else if (skipT > 0) {
                    skipT--;
                    j--;
                } else {
                    break;
                }
            }

            // If one string has exhausted characters while the other has not
            if ((i >= 0) != (j >= 0)) {
                return false;
            }

            // If both have characters, compare them
            if (i >= 0 && j >= 0) {
                if (s.charAt(i) != t.charAt(j)) {
                    return false;
                }
            }

            i--;
            j--;
        }

        return true;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.backspaceCompare("ab#c", "ad#c") : "Test 1 Failed";
        assert solver.backspaceCompare("ab##", "c#d#") : "Test 2 Failed";
        assert !solver.backspaceCompare("a#c", "b") : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 844: Backspace String Compare!");
    }
}
