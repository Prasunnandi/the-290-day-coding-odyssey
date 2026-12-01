/**
 * LeetCode 881: Boats to Save People
 * Difficulty: Medium
 * Topic: Two Pointers, Greedy, Sorting
 *
 * Pattern: Sorted Greedy Heavy-Light Extremal Pairing
 * Time Complexity: O(N log N)
 * Space Complexity: O(1) auxiliary
 */

import java.util.Arrays;

public class Solution {

    public int numRescueBoats(int[] people, int limit) {
        Arrays.sort(people);
        int left = 0;
        int right = people.length - 1;
        int boats = 0;

        while (left <= right) {
            if (people[left] + people[right] <= limit) {
                left++;
            }
            right--;
            boats++;
        }

        return boats;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numRescueBoats(new int[]{1, 2}, 3) == 1 : "Test 1 Failed";
        assert solver.numRescueBoats(new int[]{3, 2, 2, 1}, 3) == 3 : "Test 2 Failed";
        assert solver.numRescueBoats(new int[]{3, 5, 3, 4}, 5) == 4 : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 881: Boats to Save People!");
    }
}
