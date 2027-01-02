# Last updated: 1/2/2027, 3:58:18 PM
1import sys
2
3sys.setrecursionlimit(100000)
4
5
6class Solution:
7    def maxDepth(self, root: TreeNode | None) -> int:
8        return (
9            0
10            if root is None
11            else 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
12        )
13