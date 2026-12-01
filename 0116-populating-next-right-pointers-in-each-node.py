# 116. Populating Next Right Pointers in Each Node
# Problem: https://leetcode.com/problems/populating-next-right-pointers-in-each-node/
# Submitted: 2026-12-01 11:01 EST
# Intuition: Existing next pointers connect parents across each perfect-tree level.
# Approach: Connect sibling children and link right children to the next parent's left child.
# Complexity: O(n) time and O(1) extra space.

# Node is supplied by LeetCode.
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None
        level = root
        while level.left:
            node = level
            while node:
                node.left.next = node.right
                if node.next:
                    node.right.next = node.next.left
                node = node.next
            level = level.left
        return root
