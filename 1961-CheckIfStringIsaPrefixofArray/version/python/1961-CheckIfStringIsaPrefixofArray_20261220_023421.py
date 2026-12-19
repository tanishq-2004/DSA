# Last updated: 12/20/2026, 2:34:21 AM
1class Solution:
2    def isPrefixString(self, s: str, words: list[str]) -> bool:
3        prefix = ""
4        for word in words:
5            prefix += word
6            if prefix == s:
7                return True
8            if len(prefix) >= len(s):
9                return False
10        return False
11
12# Synced seamlessly with LeetHub Pro
13# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
14# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna