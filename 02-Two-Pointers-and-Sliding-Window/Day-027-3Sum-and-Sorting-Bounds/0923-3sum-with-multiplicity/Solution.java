/**
 * LeetCode 923: 3Sum With Multiplicity
 * Difficulty: Medium
 * Topic: Two Pointers, Hash Table, Math, Combinatorics
 *
 * Pattern: Value-Domain Combinatorial Arithmetic
 * Time Complexity: O(N + U^2) where U <= 101
 * Space Complexity: O(U)
 */

public class Solution {

    public int threeSumMulti(int[] arr, int target) {
        long MOD = 1_000_000_007L;
        long[] count = new long[101];
        for (int num : arr) {
            count[num]++;
        }

        long ans = 0;

        for (int x = 0; x <= 100; x++) {
            if (count[x] == 0) continue;

            for (int y = x; y <= 100; y++) {
                if (count[y] == 0) continue;

                int z = target - x - y;
                if (z < y || z > 100 || count[z] == 0) continue;

                long cx = count[x];
                long cy = count[y];
                long cz = count[z];

                if (x == y && y == z) {
                    // x == y == z: nC3
                    ans = (ans + cx * (cx - 1) * (cx - 2) / 6) % MOD;
                } else if (x == y && y < z) {
                    // x == y < z: nC2 * nC1
                    ans = (ans + (cx * (cx - 1) / 2) * cz) % MOD;
                } else if (x < y && y == z) {
                    // x < y == z: nC1 * nC2
                    ans = (ans + cx * (cy * (cy - 1) / 2)) % MOD;
                } else {
                    // x < y < z: nC1 * nC1 * nC1
                    ans = (ans + cx * cy * cz) % MOD;
                }
            }
        }

        return (int) ans;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] a1 = {1, 1, 2, 2, 3, 3, 4, 4, 5, 5};
        assert solver.threeSumMulti(a1, 8) == 20 : "Test 1 Failed";

        int[] a2 = {1, 1, 2, 2, 2, 2};
        assert solver.threeSumMulti(a2, 5) == 12 : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 923: 3Sum With Multiplicity!");
    }
}
