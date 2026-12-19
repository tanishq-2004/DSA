# Last updated: 12/20/2026, 3:21:33 AM
1class Solution:
2    def isValid(self, s: str) -> bool:
3        stack = []
4        for ch in s:
5            code = ord(ch)
6            if code in (40, 91, 123):
7                stack.append(code)
8            elif not stack:
9                return False
10            elif code == 41 and stack[-1] != 40:
11                return False
12            elif code == 93 and stack[-1] != 91:
13                return False
14            elif code == 125 and stack[-1] != 123:
15                return False
16            else:
17                stack.pop()
18        return not stack
19
20# Synced seamlessly with LeetHub Pro
21# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
22# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna