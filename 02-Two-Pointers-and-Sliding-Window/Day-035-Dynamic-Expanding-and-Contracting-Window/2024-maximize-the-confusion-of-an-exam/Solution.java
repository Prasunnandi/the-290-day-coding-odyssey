/**
 * LeetCode 2024: Maximize the Confusion of an Exam
 * Difficulty: Medium
 * Topic: Sliding Window & String
 *
 * Pattern: Binary Majority Flip Dynamic Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int maxConsecutiveAnswers(String answerKey, int k) {
        int countT = 0;
        int countF = 0;
        int left = 0;

        for (int right = 0; right < answerKey.length(); right++) {
            if (answerKey.charAt(right) == 'T') {
                countT++;
            } else {
                countF++;
            }

            if (Math.min(countT, countF) > k) {
                if (answerKey.charAt(left) == 'T') {
                    countT--;
                } else {
                    countF--;
                }
                left++;
            }
        }

        return answerKey.length() - left;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.maxConsecutiveAnswers("TTFF", 2) == 4 : "Test 1 Failed";
        assert solver.maxConsecutiveAnswers("TFFT", 1) == 3 : "Test 2 Failed";
        assert solver.maxConsecutiveAnswers("TTFTTFTT", 1) == 5 : "Test 3 Failed";
        assert solver.maxConsecutiveAnswers("FFTF", 0) == 2 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 2024!");
    }
}
