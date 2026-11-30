/**
 * LeetCode 42: Trapping Rain Water
 * Difficulty: Hard
 * Topic: Two Pointers, Dynamic Programming, Stack
 *
 * Pattern: Dual-Elevation Peak Boundary Convergence
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int trap(int[] height) {
        if (height == null || height.length == 0) {
            return 0;
        }

        int left = 0;
        int right = height.length - 1;
        int leftMax = 0;
        int rightMax = 0;
        int water = 0;

        while (left < right) {
            if (height[left] < height[right]) {
                if (height[left] >= leftMax) {
                    leftMax = height[left];
                } else {
                    water += leftMax - height[left];
                }
                left++;
            } else {
                if (height[right] >= rightMax) {
                    rightMax = height[right];
                } else {
                    water += rightMax - height[right];
                }
                right--;
            }
        }

        return water;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] h1 = {0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1};
        assert solver.trap(h1) == 6 : "Test 1 Failed";

        int[] h2 = {4, 2, 0, 3, 2, 5};
        assert solver.trap(h2) == 9 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 42: Trapping Rain Water!");
    }
}
