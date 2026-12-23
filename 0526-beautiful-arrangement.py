# 526. Beautiful Arrangement
# Problem: https://leetcode.com/problems/beautiful-arrangement/
# Submitted: 2026-12-23 11:28 EST
# Intuition: Choose unused numbers satisfying the divisibility rule at each position.
# Approach: Backtrack with a used set and memoize by its frozenset, which also determines position.
# Complexity: O(n^2 * 2^n) upper-bound time and O(n * 2^n) space with copied frozenset keys.

class Solution:
    def countArrangement(self, n: int) -> int:
        memo = {}

        def dfs(i, used):
            if i > n:
                return 1
            key = frozenset(used)
            if key in memo:
                return memo[key]
            total = 0
            for num in range(1, n + 1):
                if num not in used and (num % i == 0 or i % num == 0):
                    used.add(num)
                    total += dfs(i + 1, used)
                    used.remove(num)
            memo[key] = total
            return total

        return dfs(1, set())
