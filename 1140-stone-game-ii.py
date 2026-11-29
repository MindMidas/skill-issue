# 1140. Stone Game II
# Problem: https://leetcode.com/problems/stone-game-ii/
# Submitted: 2026-11-29 10:35 EST
# Intuition: Your score is the remaining sum minus the best score your opponent can obtain.
# Approach: Memoize each pile index and M; try every legal take using suffix sums.
# Complexity: O(n^3) time and O(n^2) space.

class Solution:
    def stoneGameII(self, piles: list[int]) -> int:
        n = len(piles)
        memo = {}
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]

        def dfs(i, M):
            if i == n:
                return 0
            if (i, M) in memo:
                return memo[(i, M)]
            leftover = suffix[i]
            best = 0
            for X in range(1, min(2 * M, n - i) + 1):
                opp_score = dfs(i + X, max(M, X))
                curr_score = leftover - opp_score
                best = max(best, curr_score)
            memo[(i, M)] = best
            return best

        return dfs(0, 1)
