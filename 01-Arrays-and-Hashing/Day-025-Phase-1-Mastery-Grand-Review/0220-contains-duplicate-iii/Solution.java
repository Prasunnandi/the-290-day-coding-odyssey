/**
 * LeetCode 220: Contains Duplicate III
 * Difficulty: Hard
 * Topic: Arrays, Hash Table, Sliding Window, Bucket Sort
 *
 * Pattern: Bucket Division Value-Range Hashing
 * Time Complexity: O(N)
 * Space Complexity: O(k)
 */

import java.util.HashMap;
import java.util.Map;

public class Solution {

    public boolean containsNearbyAlmostDuplicate(int[] nums, int indexDiff, int valueDiff) {
        if (indexDiff <= 0 || valueDiff < 0) {
            return false;
        }

        Map<Long, Long> buckets = new HashMap<>();
        long width = (long) valueDiff + 1;

        for (int i = 0; i < nums.length; i++) {
            long x = nums[i];
            long bucketId = getBucketId(x, width);

            // 1. Same bucket check
            if (buckets.containsKey(bucketId)) {
                return true;
            }

            // 2. Preceding bucket check
            if (buckets.containsKey(bucketId - 1) && Math.abs(x - buckets.get(bucketId - 1)) <= valueDiff) {
                return true;
            }

            // 3. Succeeding bucket check
            if (buckets.containsKey(bucketId + 1) && Math.abs(x - buckets.get(bucketId + 1)) <= valueDiff) {
                return true;
            }

            buckets.put(bucketId, x);

            // Maintain sliding window size indexDiff
            if (i >= indexDiff) {
                long oldBucketId = getBucketId(nums[i - indexDiff], width);
                buckets.remove(oldBucketId);
            }
        }

        return false;
    }

    private long getBucketId(long val, long width) {
        // Floor division in Java for negative coordinates
        return val < 0 ? ((val + 1) / width - 1) : (val / width);
    }

    public static void main(String[] args) {
        Solution solver = new Solution();

        int[] n1 = {1, 2, 3, 1};
        assert solver.containsNearbyAlmostDuplicate(n1, 3, 0) : "Test 1 Failed";

        int[] n2 = {1, 5, 9, 1, 5, 9};
        assert !solver.containsNearbyAlmostDuplicate(n2, 2, 3) : "Test 2 Failed";

        int[] n3 = {-3, 3, -6};
        assert solver.containsNearbyAlmostDuplicate(n3, 2, 3) : "Test 3 Failed";

        System.out.println("All Java tests passed for LeetCode 220: Contains Duplicate III!");
    }
}
