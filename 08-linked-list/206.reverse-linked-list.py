from __future__ import annotations

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    class ListNode:
        val: int
        next: Optional[ListNode]

class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous = None
        current = head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        return previous
