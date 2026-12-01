/**
 * LeetCode 1577: Number of Ways Where Square Equals Product of Two Numbers
 * Difficulty: Medium
 * Topic: Two Pointers, Hash Table, Math, Sorting
 *
 * Pattern: Frequency-Compressed Sorted Product Two Pointers (64-bit safe)
 * Time Complexity: O(U1 * U2 + N log N + M log M)
 * Space Complexity: O(N + M)
 */

import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

public class Solution {

    private int countOneDirection(int[] squaresArr, int[] factorsArr) {
        if (factorsArr.length < 2) {
            return 0;
        }

        // Compress squaresArr counts
        Map<Integer, Integer> sqCounts = new HashMap<>();
        for (int x : squaresArr) {
            sqCounts.put(x, sqCounts.getOrDefault(x, 0) + 1);
        }

        // Sort factorsArr to build compressed (value, freq) arrays
        int[] sortedFactors = factorsArr.clone();
        Arrays.sort(sortedFactors);

        int m = sortedFactors.length;
        int[] uniqueVals = new int[m];
        int[] uniqueFreqs = new int[m];
        int u = 0;

        for (int i = 0; i < m; i++) {
            if (u == 0 || uniqueVals[u - 1] != sortedFactors[i]) {
                uniqueVals[u] = sortedFactors[i];
                uniqueFreqs[u] = 1;
                u++;
            } else {
                uniqueFreqs[u - 1]++;
            }
        }

        long minProd = (long) uniqueVals[0] * uniqueVals[0];
        long maxProd = (long) uniqueVals[u - 1] * uniqueVals[u - 1];
        long totalWays = 0;

        for (Map.Entry<Integer, Integer> entry : sqCounts.entrySet()) {
            long x = entry.getKey();
            long cx = entry.getValue();
            long target = x * x; // Use 64-bit long to prevent overflow (up to 10^10)

            if (target < minProd || target > maxProd) {
                continue;
            }

            int left = 0;
            int right = u - 1;

            while (left <= right) {
                long prod = (long) uniqueVals[left] * uniqueVals[right];

                if (prod < target) {
                    left++;
                } else if (prod > target) {
                    right--;
                } else {
                    if (left == right) {
                        long freq = uniqueFreqs[left];
                        totalWays += cx * (freq * (freq - 1) / 2);
                        break;
                    } else {
                        totalWays += cx * ((long) uniqueFreqs[left] * uniqueFreqs[right]);
                        left++;
                        right--;
                    }
                }
            }
        }

        return (int) totalWays;
    }

    public int numTriplets(int[] nums1, int[] nums2) {
        return countOneDirection(nums1, nums2) + countOneDirection(nums2, nums1);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.numTriplets(new int[]{7, 4}, new int[]{5, 2, 8, 9}) == 1 : "Test 1 Failed";
        assert solver.numTriplets(new int[]{1, 1}, new int[]{1, 1, 1}) == 9 : "Test 2 Failed";
        assert solver.numTriplets(new int[]{7, 7, 8, 3}, new int[]{1, 2, 9, 7}) == 2 : "Test 3 Failed";
        assert solver.numTriplets(new int[]{100000, 100000}, new int[]{100000, 100000}) == 4 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 1577: Number of Ways Where Square Equals Product of Two Numbers!");
    }
}
