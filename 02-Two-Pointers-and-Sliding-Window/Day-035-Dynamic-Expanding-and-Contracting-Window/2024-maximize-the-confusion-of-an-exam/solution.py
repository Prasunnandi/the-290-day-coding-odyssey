"""
LeetCode 2024: Maximize the Confusion of an Exam
Difficulty: Medium
Topic: Sliding Window & String

Pattern: Binary Majority Flip Dynamic Sliding Window
Time Complexity: O(N)
Space Complexity: O(1) strictly constant space
"""


class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        """
        Finds maximum consecutive 'T's or 'F's achievable with at most k flips.
        A window is valid iff min(count_T, count_F) <= k.
        """
        count_t = 0
        count_f = 0
        left = 0

        for ch in answerKey:
            if ch == "T":
                count_t += 1
            else:
                count_f += 1

            # If minority character count exceeds flip budget k, advance left by 1
            if min(count_t, count_f) > k:
                if answerKey[left] == "T":
                    count_t -= 1
                else:
                    count_f -= 1
                left += 1

        return len(answerKey) - left


def main():
    solver = Solution()

    # Test 1: "TTFF", k = 2 -> 4 ("TTTT" or "FFFF")
    assert solver.maxConsecutiveAnswers("TTFF", 2) == 4, "Test 1 Failed"

    # Test 2: "TFFT", k = 1 -> 3 ("TTFT" -> "TTT" or "TFFF")
    assert solver.maxConsecutiveAnswers("TFFT", 1) == 3, "Test 2 Failed"

    # Test 3: "TTFTTFTT", k = 1 -> 5
    assert solver.maxConsecutiveAnswers("TTFTTFTT", 1) == 5, "Test 3 Failed"

    # Test 4: k = 0 -> longest homogeneous run
    assert solver.maxConsecutiveAnswers("FFTF", 0) == 2, "Test 4 Failed"

    print("All tests passed for LeetCode 2024: Maximize the Confusion of an Exam!")


if __name__ == "__main__":
    main()
