# Last updated: 12/20/2026, 4:02:13 PM
1class Solution:
2    def searchInsert(self, nums: list[int], target: int) -> int:
3        lo, hi = 0, len(nums)
4        while lo < hi:
5            mid = (lo + hi) // 2
6            if nums[mid] < target:
7                lo = mid + 1
8            else:
9                hi = mid
10        return lo
11
12# Synced seamlessly with LeetHub Pro
13# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
14# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna