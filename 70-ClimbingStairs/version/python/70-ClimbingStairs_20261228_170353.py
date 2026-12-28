# Last updated: 12/28/2026, 5:03:53 PM
1class Solution:
2    def climbStairs(self, n: int) -> int:
3        a, b = 1, 1
4        for _ in range(n - 1):
5            a, b = b, a + b
6        return b