# 1306. Jump Game III
# Problem: https://leetcode.com/problems/jump-game-iii/
# Submitted: 2026-11-28 15:59 EST
# Intuition: Treat each index as a node with two possible jumps.
# Approach: Depth-first search reachable indices, tracking visits to prevent cycles.
# Complexity: O(n) time and space.

class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        n = len(arr)
        visited = set()

        def dfs(i):
            if i > n - 1 or i < 0:
                return False
            if arr[i] == 0:
                return True
            if i in visited:
                return False
            visited.add(i)
            return dfs(i + arr[i]) or dfs(i - arr[i])

        return dfs(start)
