# 82. Remove Duplicates from Sorted List II
# Problem: https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/
# Submitted: 2026-11-28 17:16 EST
# Intuition: Equal values are contiguous, so skip their entire run.
# Approach: Keep the last retained node and reconnect it after each duplicate run.
# Complexity: O(n) time and O(1) extra space.

from __future__ import annotations

# ListNode is supplied by LeetCode.
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return None
        dummy = ListNode(0, head)
        last_valid = dummy
        curr = head
        while curr:
            if curr.next and curr.val == curr.next.val:
                dup = curr.val
                while curr and curr.val == dup:
                    curr = curr.next
                last_valid.next = curr
            else:
                last_valid = curr
                curr = curr.next
        return dummy.next
