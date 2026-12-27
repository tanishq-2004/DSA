# Last updated: 12/27/2026, 3:53:48 PM
1class Solution:
2    def mySqrt(self, x: int) -> int:
3        lo, hi = 0, x + 1
4        while lo + 1 < hi:
5            mid = (lo + hi) // 2
6            lo, hi = (mid, hi) if mid * mid <= x else (lo, mid)
7        return lo
8
9# Synced seamlessly with LeetHub Pro
10# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
11# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna