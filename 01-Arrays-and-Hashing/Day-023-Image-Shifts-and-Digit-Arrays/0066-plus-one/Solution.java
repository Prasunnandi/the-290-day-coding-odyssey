/**
 * LeetCode 66: Plus One
 * Difficulty: Easy
 * Topic: Arrays & Math
 *
 * Pattern: In-Place Least-Significant Carry Ripple with Early Exit
 * Time Complexity: O(N)
 * Space Complexity: O(1) in-place
 */

import java.util.Arrays;

public class Solution {

    public int[] plusOne(int[] digits) {
        int n = digits.length;

        for (int i = n - 1; i >= 0; i--) {
            if (digits[i] < 9) {
                digits[i]++;
                return digits; // Early exit on first non-9 digit
            }
            digits[i] = 0;
        }

        // If loop completes, all digits were 9 (e.g., 999 -> 1000)
        int[] result = new int[n + 1];
        result[0] = 1;
        // Remaining elements default to 0 in Java
        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert Arrays.equals(solver.plusOne(new int[]{1, 2, 3}), new int[]{1, 2, 4}) : "Test 1 Failed";
        assert Arrays.equals(solver.plusOne(new int[]{4, 3, 2, 1}), new int[]{4, 3, 2, 2}) : "Test 2 Failed";
        assert Arrays.equals(solver.plusOne(new int[]{9}), new int[]{1, 0}) : "Test 3 Failed";
        assert Arrays.equals(solver.plusOne(new int[]{9, 9, 9}), new int[]{1, 0, 0, 0}) : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 66: Plus One!");
    }
}
