/**
 * LeetCode 989: Add to Array-Form of Integer
 * Difficulty: Easy
 * Topic: Arrays & Math
 *
 * Pattern: Place-Value Ingestion & Carry Ripple
 * Time Complexity: O(max(N, log10(K)))
 * Space Complexity: O(1) auxiliary space
 */

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

public class Solution {

    public List<Integer> addToArrayForm(int[] num, int k) {
        List<Integer> result = new ArrayList<>();
        int i = num.length - 1;

        while (i >= 0 || k > 0) {
            if (i >= 0) {
                k += num[i];
                i--;
            }
            result.add(k % 10);
            k /= 10;
        }

        Collections.reverse(result);
        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        List<Integer> r1 = solver.addToArrayForm(new int[]{1, 2, 0, 0}, 34);
        assert r1.equals(List.of(1, 2, 3, 4)) : "Test 1 Failed";

        List<Integer> r2 = solver.addToArrayForm(new int[]{2, 7, 4}, 181);
        assert r2.equals(List.of(4, 5, 5)) : "Test 2 Failed";

        List<Integer> r3 = solver.addToArrayForm(new int[]{2, 1, 5}, 806);
        assert r3.equals(List.of(1, 0, 2, 1)) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 989: Add to Array-Form of Integer!");
    }
}
