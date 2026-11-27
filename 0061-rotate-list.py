# 61. Rotate List
# Problem: https://leetcode.com/problems/rotate-list/
# Submitted: 2026-11-27 12:14 EST
# Intuition: The final k nodes move to the front; rotations repeat every list length.
# Approach: Find the length and tail, normalize k, split at n - k, and reconnect the tail.
# Complexity: O(n) time and O(1) extra space.

from __future__ import annotations

# ListNode is supplied by LeetCode.
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head:
            return head
        n = 1
        ns_tail = head
        while ns_tail.next:
            ns_tail = ns_tail.next
            n += 1
        k = k % n
        if k == 0:
            return head
        start = n - k
        tail = head
        i = 1
        while i < start:
            tail = tail.next
            i += 1
        ns_head = tail.next
        tail.next = None
        ns_tail.next = head
        return ns_head
