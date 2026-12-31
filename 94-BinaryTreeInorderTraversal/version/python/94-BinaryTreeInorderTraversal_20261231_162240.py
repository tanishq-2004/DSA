# Last updated: 12/31/2026, 4:22:40 PM
1class Solution:
2    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
3        return [] if not root else self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)
4        