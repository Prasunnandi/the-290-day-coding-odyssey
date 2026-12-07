"""
LeetCode 30: Substring with Concatenation of All Words
Difficulty: Hard
Topic: Sliding Window, Hash Table, String

Pattern: Modulo-Offset Word-Stride Sliding Window
Time Complexity: O(N) across word_len offsets (every chunk processed <= 2 times)
Space Complexity: O(M) distinct words map
"""

from collections import Counter, defaultdict
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        """
        Finds all starting indices in s of substrings formed by concatenating
        all words in `words` (each of equal length) in any order.
        Runs `word_len` independent word-stride sliding windows.
        """
        if not s or not words or not words[0]:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)

        if n < total_len:
            return []

        target_counts = Counter(words)
        result = []

        # Partition starting positions by offset modulo word_len
        for offset in range(word_len):
            left = offset
            curr_counts = defaultdict(int)
            matched = 0

            for right in range(offset, n - word_len + 1, word_len):
                word = s[right : right + word_len]

                if word not in target_counts:
                    # Unrecognized word breaks any valid window; hard reset
                    curr_counts.clear()
                    matched = 0
                    left = right + word_len
                else:
                    curr_counts[word] += 1
                    matched += 1

                    # Shrink left by word_len steps until frequency excess clears
                    while curr_counts[word] > target_counts[word]:
                        left_word = s[left : left + word_len]
                        curr_counts[left_word] -= 1
                        matched -= 1
                        left += word_len

                    if matched == num_words:
                        result.append(left)

        return result


def main():
    solver = Solution()

    # Test 1: "barfoothefoobarman", ["foo","bar"] -> [0, 9]
    assert sorted(solver.findSubstring("barfoothefoobarman", ["foo", "bar"])) == [0, 9], "Test 1 Failed"

    # Test 2: No match
    assert solver.findSubstring("wordgoodgoodgoodbestword", ["word", "good", "best", "word"]) == [], "Test 2 Failed"

    # Test 3: Multiple matches with overlapping offsets
    assert sorted(solver.findSubstring("barfoofoobarthefoobarman", ["bar", "foo", "the"])) == [6, 9, 12], "Test 3 Failed"

    # Test 4: Non-zero offset match ("lingmindraboofooowingdingbarrwingmonkeypoundcake")
    s4 = "lingmindraboofooowingdingbarrwingmonkeypoundcake"
    assert solver.findSubstring(s4, ["fooo", "barr", "wing", "ding", "wing"]) == [13], "Test 4 Failed"

    print("All tests passed for LeetCode 30: Substring with Concatenation of All Words!")


if __name__ == "__main__":
    main()
