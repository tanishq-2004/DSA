# Last updated: 1/1/2027, 4:32:47 PM
1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n: int) -> int:
6        lo, hi = 1, n
7        while lo < hi:
8            mid = (lo + hi) // 2
9            if isBadVersion(mid):
10                hi = mid
11            else:
12                lo = mid + 1
13        return lo
14        