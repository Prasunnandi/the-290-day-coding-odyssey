/**
 * LeetCode 11: Container With Most Water
 * Difficulty: Medium
 * Topic: Two Pointers & Greedy
 *
 * Pattern: Greedy Bottleneck Elimination
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int maxArea(int[] height) {
        int left = 0;
        int right = height.length - 1;
        int maxWater = 0;

        while (left < right) {
            int width = right - left;
            int hLeft = height[left];
            int hRight = height[right];

            int currentArea = width * Math.min(hLeft, hRight);
            if (currentArea > maxWater) {
                maxWater = currentArea;
            }

            if (hLeft < hRight) {
                left++;
            } else {
                right--;
            }
        }

        return maxWater;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] h1 = {1, 8, 6, 2, 5, 4, 8, 3, 7};
        assert solver.maxArea(h1) == 49 : "Test 1 Failed";

        int[] h2 = {1, 1};
        assert solver.maxArea(h2) == 1 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 11: Container With Most Water!");
    }
}
