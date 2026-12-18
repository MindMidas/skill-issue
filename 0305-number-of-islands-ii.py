# 305. Number of Islands II
# Problem: https://leetcode.com/problems/number-of-islands-ii/
# Submitted: 2026-12-18 12:10 EST
# Intuition: Each new land cell starts an island and merges any distinct neighboring components.
# Approach: Store disjoint-set parents for land cells, follow parent chains, and decrement on each union.
# Complexity: O(k^2) worst-case time and O(k) space; this version has no rank or path compression.

class Solution:
    def numIslands2(self, m: int, n: int, positions: list[list[int]]) -> list[int]:
        result = []
        parents = {}
        count = 0
        for r, c in positions:
            if (r, c) not in parents:
                parents[(r, c)] = (r, c)
                count += 1
                for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) in parents:
                        root_neighbor = (nr, nc)
                        while parents[root_neighbor] != root_neighbor:
                            root_neighbor = parents[root_neighbor]
                        root_curr = (r, c)
                        while parents[root_curr] != root_curr:
                            root_curr = parents[root_curr]
                        if root_curr != root_neighbor:
                            parents[root_curr] = root_neighbor
                            count -= 1
            result.append(count)
        return result
