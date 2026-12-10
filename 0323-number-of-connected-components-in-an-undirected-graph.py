# 323. Number of Connected Components in an Undirected Graph
# Problem: https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/
# Submitted: 2026-12-10 11:39 EST
# Intuition: Each BFS from an unvisited node discovers one entire component.
# Approach: Build an adjacency list and remove reached vertices from an unvisited set.
# Complexity: O(V + E) time and space.

from collections import deque, defaultdict


class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        count = 0
        unvisited = set(range(n))
        queue = deque([])
        while unvisited:
            count += 1
            root = unvisited.pop()
            queue.append(root)
            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if neighbor in unvisited:
                        unvisited.remove(neighbor)
                        queue.append(neighbor)
        return count
