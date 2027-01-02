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
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def get_leaves(root, leaves):
            if root is None:
                return

            if root.left is None and root.right is None:
                leaves.append(root.val)
                return

            get_leaves(root.left, leaves)
            get_leaves(root.right, leaves)

        leaves1 = []
        leaves2 = []

        get_leaves(root1, leaves1)
        get_leaves(root2, leaves2)

        return leaves1 == leaves2