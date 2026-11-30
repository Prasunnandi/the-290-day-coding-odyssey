"""
LeetCode 844: Backspace String Compare
Difficulty: Easy
Topic: Two Pointers, String, Stack

Pattern: Reverse Two-Pointer Active Character Scan
Time Complexity: O(N + M)
Space Complexity: O(1) strictly in-place
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        """
        Compares two strings with backspaces ('#') in O(1) space
        by traversing backwards from right to left.
        """
        i = len(s) - 1
        j = len(t) - 1
        skip_s = 0
        skip_t = 0

        while i >= 0 or j >= 0:
            # 1. Find next valid character in s
            while i >= 0:
                if s[i] == "#":
                    skip_s += 1
                    i -= 1
                elif skip_s > 0:
                    skip_s -= 1
                    i -= 1
                else:
                    break

            # 2. Find next valid character in t
            while j >= 0:
                if t[j] == "#":
                    skip_t += 1
                    j -= 1
                elif skip_t > 0:
                    skip_t -= 1
                    j -= 1
                else:
                    break

            # 3. Compare active characters
            char_s = s[i] if i >= 0 else None
            char_t = t[j] if j >= 0 else None

            if char_s != char_t:
                return False

            i -= 1
            j -= 1

        return True


def main():
    solver = Solution()

    # Test 1: s = "ab#c", t = "ad#c" -> True ("ac" == "ac")
    assert solver.backspaceCompare("ab#c", "ad#c") is True, "Test 1 Failed"

    # Test 2: s = "ab##", t = "c#d#" -> True ("" == "")
    assert solver.backspaceCompare("ab##", "c#d#") is True, "Test 2 Failed"

    # Test 3: s = "a#c", t = "b" -> False ("c" != "b")
    assert solver.backspaceCompare("a#c", "b") is False, "Test 3 Failed"

    print("All tests passed for LeetCode 844: Backspace String Compare!")


if __name__ == "__main__":
    main()
