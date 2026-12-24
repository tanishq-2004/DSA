# Last updated: 12/24/2026, 3:13:05 PM
1class Solution:
2    def removeElement(self, nums: list[int], val: int) -> int: nums[:] = [x for x in nums if x != val]; return len(nums)
3
4# Synced seamlessly with LeetHub Pro
5# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
6# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna