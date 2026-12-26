# Last updated: 12/26/2026, 3:46:08 PM
1class Solution:
2    def plusOne(self, digits: list[int]) -> list[int]:
3        for i in range(len(digits) - 1, -1, -1):
4            if digits[i] < 9:
5                digits[i] += 1
6                return digits
7            digits[i] = 0
8        return [1] + digits
9
10# Synced seamlessly with LeetHub Pro
11# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
12# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna