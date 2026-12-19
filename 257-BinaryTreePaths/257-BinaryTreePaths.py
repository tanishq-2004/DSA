# Last updated: 12/20/2026, 2:19:43 AM
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        paths = []
        path = []

        def visit(node: TreeNode) -> None:
            path.append(str(node.val))
            if node.left is None and node.right is None:
                paths.append("->".join(path))
            if node.left is not None:
                visit(node.left)
            if node.right is not None:
                visit(node.right)
            path.pop()

        if root is not None:
            visit(root)
        return paths
