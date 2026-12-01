/**
 * LeetCode 845: Longest Mountain in Array
 * Difficulty: Medium
 * Topic: Two Pointers & Arrays
 *
 * Pattern: Base-to-Peak-to-Valley Two-Pointer Scan
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int longestMountain(int[] arr) {
        int n = arr.length;
        int longest = 0;
        int base = 0;

        while (base < n) {
            int end = base;

            // Climb uphill if possible
            if (end + 1 < n && arr[end] < arr[end + 1]) {
                while (end + 1 < n && arr[end] < arr[end + 1]) {
                    end++;
                }

                // If peak can descend downhill, record mountain span
                if (end + 1 < n && arr[end] > arr[end + 1]) {
                    while (end + 1 < n && arr[end] > arr[end + 1]) {
                        end++;
                    }
                    longest = Math.max(longest, end - base + 1);
                }
            }

            base = Math.max(end, base + 1);
        }

        return longest;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.longestMountain(new int[]{2, 1, 4, 7, 3, 2, 5}) == 5 : "Test 1 Failed";
        assert solver.longestMountain(new int[]{2, 2, 2}) == 0 : "Test 2 Failed";
        assert solver.longestMountain(new int[]{1, 3, 1, 4, 5, 2, 1}) == 5 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 845: Longest Mountain in Array!");
    }
}
