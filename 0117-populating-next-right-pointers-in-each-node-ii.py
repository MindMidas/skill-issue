# 117. Populating Next Right Pointers in Each Node II
# Problem: https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/
# Submitted: 2026-12-07 16:42 EST
# Intuition: Nodes encountered consecutively within a BFS level are next-pointer neighbors.
# Approach: Process one queue level at a time, linking each previous node and clearing the final next.
# Complexity: O(n) time and O(w) queue space for maximum width w.

from collections import deque


# Node is supplied by LeetCode.
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if not root:
            return
        queue = deque([root])
        while queue:
            level = len(queue)
            prev = None
            for _ in range(level):
                node = queue.popleft()
                if prev:
                    prev.next = node
                prev = node
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            prev.next = None
        return root
