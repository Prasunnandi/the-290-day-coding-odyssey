/**
 * LeetCode 904: Fruit Into Baskets
 * Difficulty: Medium
 * Topic: Sliding Window, Hash Table, Arrays
 *
 * Pattern: At-Most-2-Distinct-Keys Dynamic Sliding Window
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public int totalFruit(int[] fruits) {
        Map<Integer, Integer> basket = new HashMap<>();
        int left = 0;
        int maxFruits = 0;

        for (int right = 0; right < fruits.length; right++) {
            basket.put(fruits[right], basket.getOrDefault(fruits[right], 0) + 1);

            while (basket.size() > 2) {
                int leftFruit = fruits[left];
                int updatedCount = basket.get(leftFruit) - 1;
                if (updatedCount == 0) {
                    basket.remove(leftFruit);
                } else {
                    basket.put(leftFruit, updatedCount);
                }
                left++;
            }

            maxFruits = Math.max(maxFruits, right - left + 1);
        }

        return maxFruits;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.totalFruit(new int[]{1, 2, 1}) == 3 : "Test 1 Failed";
        assert solver.totalFruit(new int[]{0, 1, 2, 2}) == 3 : "Test 2 Failed";
        assert solver.totalFruit(new int[]{1, 2, 3, 2, 2}) == 4 : "Test 3 Failed";
        assert solver.totalFruit(new int[]{3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4}) == 5 : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 904: Fruit Into Baskets!");
    }
}
