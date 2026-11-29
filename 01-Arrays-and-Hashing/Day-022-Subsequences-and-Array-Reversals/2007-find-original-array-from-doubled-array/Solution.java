/**
 * LeetCode 2007: Find Original Array From Doubled Array
 * Difficulty: Medium
 * Topic: Arrays, Hash Table, Greedy, Sorting
 *
 * Pattern: Frequency Tabulation & Greedy Smallest Match
 * Time Complexity: O(N log N) or O(N + M) using frequency array
 * Space Complexity: O(N)
 */

import java.util.Arrays;

public class Solution {

    public int[] findOriginalArray(int[] changed) {
        int n = changed.length;
        if (n % 2 != 0) {
            return new int[0];
        }

        // Find max value to determine frequency array size
        int maxVal = 0;
        for (int num : changed) {
            if (num > maxVal) {
                maxVal = num;
            }
        }

        int[] freq = new int[maxVal + 1];
        for (int num : changed) {
            freq[num]++;
        }

        int[] original = new int[n / 2];
        int writeIdx = 0;

        // Handle zero separately
        if (freq[0] % 2 != 0) {
            return new int[0];
        }
        int zeroPairs = freq[0] / 2;
        for (int i = 0; i < zeroPairs; i++) {
            original[writeIdx++] = 0;
        }
        freq[0] = 0;

        // Process elements in ascending order from 1 to maxVal
        for (int i = 1; i <= maxVal; i++) {
            if (freq[i] == 0) continue;

            int count = freq[i];
            int doubled = i * 2;

            // Check if doubled value is out of bounds or insufficient
            if (doubled > maxVal || freq[doubled] < count) {
                return new int[0];
            }

            for (int k = 0; k < count; k++) {
                original[writeIdx++] = i;
            }

            freq[doubled] -= count;
            freq[i] = 0;
        }

        return original;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] t1 = {1, 3, 4, 2, 6, 8};
        int[] r1 = solver.findOriginalArray(t1);
        Arrays.sort(r1);
        assert Arrays.equals(r1, new int[]{1, 3, 4}) : "Test 1 Failed";

        int[] t2 = {6, 3, 0, 1};
        assert solver.findOriginalArray(t2).length == 0 : "Test 2 Failed";

        int[] t3 = {0, 0, 0, 0};
        assert Arrays.equals(solver.findOriginalArray(t3), new int[]{0, 0}) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 2007: Find Original Array From Doubled Array!");
    }
}
