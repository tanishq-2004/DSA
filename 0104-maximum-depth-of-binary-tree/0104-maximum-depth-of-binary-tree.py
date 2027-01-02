import sys

sys.setrecursionlimit(100000)


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        return (
            0
            if root is None
            else 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        )


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna