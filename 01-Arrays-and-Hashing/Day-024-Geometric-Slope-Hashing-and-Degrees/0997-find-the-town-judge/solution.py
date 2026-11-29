"""
LeetCode 997: Find the Town Judge
Difficulty: Easy
Topic: Arrays, Hash Table, Graph

Pattern: Net Degree Balance Tabulation
Time Complexity: O(N + E) where E = len(trust)
Space Complexity: O(N) for net degree array
"""

from typing import List


class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        """
        The town judge trusts nobody (out_degree = 0) and is trusted
        by everyone else (in_degree = n - 1).
        Net degree balance = in_degree - out_degree = n - 1.
        """
        net_degree = [0] * (n + 1)

        for person_a, person_b in trust:
            net_degree[person_a] -= 1  # Outgoing trust reduces score
            net_degree[person_b] += 1  # Incoming trust increases score

        for person in range(1, n + 1):
            if net_degree[person] == n - 1:
                return person

        return -1


def main():
    solver = Solution()

    # Test 1: n = 2, trust = [[1,2]]
    assert solver.findJudge(2, [[1, 2]]) == 2, "Test 1 Failed"

    # Test 2: n = 3, trust = [[1,3],[2,3]]
    assert solver.findJudge(3, [[1, 3], [2, 3]]) == 3, "Test 2 Failed"

    # Test 3: n = 3, trust = [[1,3],[2,3],[3,1]]
    assert solver.findJudge(3, [[1, 3], [2, 3], [3, 1]]) == -1, "Test 3 Failed"

    # Test 4: n = 1, no trust edges
    assert solver.findJudge(1, []) == 1, "Test 4 Failed"

    print("All tests passed for LeetCode 997: Find the Town Judge!")


if __name__ == "__main__":
    main()
