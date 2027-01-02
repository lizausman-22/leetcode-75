from __future__ import annotations

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    class TreeNode:
        val: int
        left: Optional[TreeNode]
        right: Optional[TreeNode]

        def __init__(
            self,
            val: int = 0,
            left: Optional[TreeNode] = None,
            right: Optional[TreeNode] = None,
        ) -> None: ...


class Solution:
    def goodNodes(self, root: TreeNode | None) -> int:
        def dfs(node, max_value):
            if node is None:
                return 0

            count = 0

            if node.val >= max_value:
                count = 1
                max_value = node.val

            count += dfs(node.left, max_value)
            count += dfs(node.right, max_value)

            return count

        return dfs(root, root.val)
        