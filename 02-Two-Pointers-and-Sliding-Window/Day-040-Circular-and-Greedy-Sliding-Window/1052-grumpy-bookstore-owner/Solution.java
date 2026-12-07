/**
 * LeetCode 1052: Grumpy Bookstore Owner
 * Difficulty: Medium
 * Topic: Sliding Window & Arrays
 *
 * Pattern: Baseline + Fixed-Width Salvage Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int maxSatisfied(int[] customers, int[] grumpy, int minutes) {
        int baselineSatisfied = 0;
        int currSalvaged = 0;
        int maxSalvaged = 0;

        for (int i = 0; i < customers.length; i++) {
            if (grumpy[i] == 0) {
                baselineSatisfied += customers[i];
            } else {
                currSalvaged += customers[i];
            }

            if (i >= minutes && grumpy[i - minutes] == 1) {
                currSalvaged -= customers[i - minutes];
            }

            if (currSalvaged > maxSalvaged) {
                maxSalvaged = currSalvaged;
            }
        }

        return baselineSatisfied + maxSalvaged;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxSatisfied(
            new int[]{1, 0, 1, 2, 1, 1, 7, 5},
            new int[]{0, 1, 0, 1, 0, 1, 0, 1},
            3
        ) == 16 : "Test 1 Failed";

        assert solver.maxSatisfied(new int[]{1}, new int[]{0}, 1) == 1 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 1052!");
    }
}
