/**
 * LeetCode 1423: Maximum Points You Can Obtain from Cards
 * Difficulty: Medium
 * Topic: Sliding Window, Prefix Sum, Arrays
 *
 * Pattern: Complementary Interior Min-Sum Fixed Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int maxScore(int[] cardPoints, int k) {
        int n = cardPoints.length;
        int totalSum = 0;
        for (int pt : cardPoints) {
            totalSum += pt;
        }

        int midLen = n - k;
        if (midLen == 0) {
            return totalSum;
        }

        int windowSum = 0;
        for (int i = 0; i < midLen; i++) {
            windowSum += cardPoints[i];
        }

        int minWindowSum = windowSum;
        for (int i = midLen; i < n; i++) {
            windowSum += cardPoints[i] - cardPoints[i - midLen];
            if (windowSum < minWindowSum) {
                minWindowSum = windowSum;
            }
        }

        return totalSum - minWindowSum;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxScore(new int[]{1, 2, 3, 4, 5, 6, 1}, 3) == 12 : "Test 1 Failed";
        assert solver.maxScore(new int[]{2, 2, 2}, 2) == 4 : "Test 2 Failed";
        assert solver.maxScore(new int[]{9, 7, 7, 9, 7, 7, 9}, 7) == 55 : "Test 3 Failed";
        assert solver.maxScore(new int[]{1, 1000, 1}, 1) == 1 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1423!");
    }
}
