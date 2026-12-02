# 234. Palindrome Linked List
# Problem: https://leetcode.com/problems/palindrome-linked-list/
# Submitted: 2026-12-02 13:39 EST
# Intuition: The first half must equal the reversed second half.
# Approach: Find the midpoint, reverse the suffix, and compare nodes from both ends.
# Complexity: O(n) time and O(1) extra space; mutates the list.

from __future__ import annotations

# ListNode is supplied by LeetCode.
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if not head or not head.next:
            return True
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        curr = slow
        prev = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        left = head
        right = prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True
