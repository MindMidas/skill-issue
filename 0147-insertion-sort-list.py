# 147. Insertion Sort List
# Problem: https://leetcode.com/problems/insertion-sort-list/
# Submitted: 2026-12-08 12:24 EST
# Intuition: Move each out-of-order node into its place within the sorted prefix.
# Approach: Unlink a smaller node, scan from a dummy head to insert it, and resume the scan.
# Complexity: O(n^2) time and O(1) extra space.

from __future__ import annotations

# ListNode is supplied by LeetCode.
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        dummy = ListNode(next=head)
        curr = head
        prev = None
        while curr:
            if prev is not None:
                if curr.val < prev.val:
                    prev.next = curr.next
                    to_insert = curr
                    curr = dummy
                    while True:
                        if to_insert.val <= curr.next.val:
                            to_insert.next = curr.next
                            curr.next = to_insert
                            break
                        curr = curr.next
                    curr = prev
            prev = curr
            curr = curr.next
        return dummy.next
