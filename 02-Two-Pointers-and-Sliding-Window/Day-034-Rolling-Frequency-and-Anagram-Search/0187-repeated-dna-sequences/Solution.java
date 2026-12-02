/**
 * LeetCode 187: Repeated DNA Sequences
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, Bit Manipulation, Rolling Hash
 *
 * Pattern: 2-Bit Rolling Integer Bitmask Hashing (Base-4 Rabin-Karp)
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class Solution {

    private int nucleotideToBits(char c) {
        switch (c) {
            case 'A': return 0;
            case 'C': return 1;
            case 'G': return 2;
            case 'T': return 3;
            default: return 0;
        }
    }

    public List<String> findRepeatedDnaSequences(String s) {
        final int WINDOW_LEN = 10;
        if (s.length() <= WINDOW_LEN) {
            return Collections.emptyList();
        }

        final int MASK = (1 << (2 * WINDOW_LEN)) - 1; // 20-bit bitmask
        int rollingHash = 0;

        Set<Integer> seen = new HashSet<>();
        Set<Integer> added = new HashSet<>();
        List<String> result = new ArrayList<>();

        for (int i = 0; i < s.length(); i++) {
            rollingHash = ((rollingHash << 2) | nucleotideToBits(s.charAt(i))) & MASK;

            if (i >= WINDOW_LEN - 1) {
                if (!seen.add(rollingHash) && added.add(rollingHash)) {
                    result.add(s.substring(i - WINDOW_LEN + 1, i + 1));
                }
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        List<String> r1 = solver.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT");
        Collections.sort(r1);
        assert r1.equals(List.of("AAAAACCCCC", "CCCCCAAAAA")) : "Test 1 Failed";

        List<String> r2 = solver.findRepeatedDnaSequences("AAAAAAAAAAAAA");
        assert r2.equals(List.of("AAAAAAAAAA")) : "Test 2 Failed";

        System.out.println("All Java tests passed for LeetCode 187: Repeated DNA Sequences!");
    }
}
