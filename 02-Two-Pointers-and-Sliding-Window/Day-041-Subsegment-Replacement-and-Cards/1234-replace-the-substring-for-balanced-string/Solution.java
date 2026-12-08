/**
 * LeetCode 1234: Replace the Substring for Balanced String
 * Difficulty: Medium
 * Topic: Sliding Window & String
 *
 * Pattern: Outer-Frequency Ceiling Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int balancedString(String s) {
        int n = s.length();
        int req = n / 4;
        int[] outside = new int[128];

        for (int i = 0; i < n; i++) {
            outside[s.charAt(i)]++;
        }

        if (outside['Q'] <= req && outside['W'] <= req && outside['E'] <= req && outside['R'] <= req) {
            return 0;
        }

        int left = 0;
        int minLen = n;

        for (int right = 0; right < n; right++) {
            outside[s.charAt(right)]--;

            while (left <= right && outside['Q'] <= req && outside['W'] <= req
                   && outside['E'] <= req && outside['R'] <= req) {
                minLen = Math.min(minLen, right - left + 1);
                outside[s.charAt(left)]++;
                left++;
            }
        }

        return minLen;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.balancedString("QWER") == 0 : "Test 1 Failed";
        assert solver.balancedString("QQWE") == 1 : "Test 2 Failed";
        assert solver.balancedString("QQQW") == 2 : "Test 3 Failed";
        assert solver.balancedString("QQQQ") == 3 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1234!");
    }
}
