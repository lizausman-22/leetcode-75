from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    class ListNode:
        val: int
        next: ListNode | None

class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head.next is None:
            return None

        count = 0
        current = head

        while current:
            count += 1
            current = current.next

        middle = count // 2

        current = head
        previous = None

        for i in range(middle):
            previous = current
            current = current.next

        previous.next = current.next

        return head