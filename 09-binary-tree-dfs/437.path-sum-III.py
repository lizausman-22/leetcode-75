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
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        prefix_count = {0: 1}

        def dfs(node, current_sum):
            if node is None:
                return 0

            current_sum += node.val

            count = prefix_count.get(current_sum - targetSum, 0)

            prefix_count[current_sum] = prefix_count.get(current_sum, 0) + 1

            count += dfs(node.left, current_sum)
            count += dfs(node.right, current_sum)

            prefix_count[current_sum] -= 1

            return count

        return dfs(root, 0)
        