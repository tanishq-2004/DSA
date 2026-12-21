# Last updated: 12/21/2026, 3:45:01 PM
1class Solution:
2    def removeDuplicates(self, nums: list[int]) -> int:
3        k = 0
4        for x in nums:
5            if k == 0 or x != nums[k - 1]:
6                nums[k] = x
7                k += 1
8        return k
9
10# Synced seamlessly with LeetHub Pro
11# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
12# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna