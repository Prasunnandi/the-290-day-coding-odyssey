/**
 * LeetCode 202: Happy Number
 * Difficulty: Easy
 * Topic: Two Pointers, Hash Table, Math
 *
 * Pattern: Floyd's Tortoise & Hare Implicit Cycle Detection
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */

public class Solution {

    private int nextNumber(int n) {
        int total = 0;
        while (n > 0) {
            int digit = n % 10;
            total += digit * digit;
            n /= 10;
        }
        return total;
    }

    public boolean isHappy(int n) {
        int slow = n;
        int fast = nextNumber(n);

        while (fast != 1 && slow != fast) {
            slow = nextNumber(slow);
            fast = nextNumber(nextNumber(fast));
        }

        return fast == 1;
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        assert solver.isHappy(19) : "Test 1 Failed";
        assert !solver.isHappy(2) : "Test 2 Failed";
        assert solver.isHappy(1) : "Test 3 Failed";
        assert solver.isHappy(7) : "Test 4 Failed";

        System.out.println("All Java tests passed for LeetCode 202: Happy Number!");
    }
}
