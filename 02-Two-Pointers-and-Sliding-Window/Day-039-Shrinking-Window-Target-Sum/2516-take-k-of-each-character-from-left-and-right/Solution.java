/**
 * LeetCode 2516: Take K of Each Character From Left and Right
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, String
 *
 * Pattern: Complement Middle Substring Frequency Ceiling
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

public class Solution {

    public int takeCharacters(String s, int k) {
        if (k == 0) {
            return 0;
        }

        int[] total = new int[3];
        for (int i = 0; i < s.length(); i++) {
            total[s.charAt(i) - 'a']++;
        }

        if (total[0] < k || total[1] < k || total[2] < k) {
            return -1;
        }

        int[] limit = {total[0] - k, total[1] - k, total[2] - k};
        int[] window = new int[3];

        int left = 0;
        int maxMiddle = 0;

        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            window[idx]++;

            while (window[idx] > limit[idx]) {
                window[s.charAt(left) - 'a']--;
                left++;
            }

            maxMiddle = Math.max(maxMiddle, right - left + 1);
        }

        return s.length() - maxMiddle;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.takeCharacters("aabaaaacaabc", 2) == 8 : "Test 1 Failed";
        assert solver.takeCharacters("a", 1) == -1 : "Test 2 Failed";
        assert solver.takeCharacters("abc", 0) == 0 : "Test 3 Failed";
        assert solver.takeCharacters("abc", 1) == 3 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 2516!");
    }
}
