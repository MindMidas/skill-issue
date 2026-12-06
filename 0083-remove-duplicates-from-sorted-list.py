# 83. Remove Duplicates from Sorted List
# Problem: https://leetcode.com/problems/remove-duplicates-from-sorted-list/
# Submitted: 2026-12-06 13:12 EST
# Intuition: Equal values occur consecutively in a sorted list.
# Approach: Skip the next node when its value equals the current value; otherwise advance.
# Complexity: O(n) time and O(1) extra space.

from __future__ import annotations

# ListNode is supplied by LeetCode.
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr = head
        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next
        return head
