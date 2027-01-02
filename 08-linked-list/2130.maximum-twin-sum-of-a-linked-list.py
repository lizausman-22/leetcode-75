from __future__ import annotations

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    class ListNode:
        val: int
        next: Optional[ListNode]

class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        previous = None
        current = slow

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        first = head
        second = previous
        max_sum = 0

        while second:
            twin_sum = first.val + second.val
            max_sum = max(max_sum, twin_sum)

            first = first.next
            second = second.next

        return max_sum