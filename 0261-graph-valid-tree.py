# 261. Graph Valid Tree
# Problem: https://leetcode.com/problems/graph-valid-tree/
# Submitted: 2026-12-10 11:24 EST
# Intuition: An undirected graph is a tree exactly when connected with n - 1 edges.
# Approach: Check the edge count and BFS from vertex zero to verify connectivity.
# Complexity: O(V + E) time and space.

from collections import deque, defaultdict


class Solution:
    def validTree(self, n: int, edges: list[list[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        queue = deque([0])
        visited = {0}
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        return len(visited) == n
