# Last updated: 12/23/2026, 4:55:34 PM
1class Solution:
2    def strStr(self, haystack: str, needle: str) -> int:
3        lps = [0] * len(needle)
4        length = 0
5        for i in range(1, len(needle)):
6            while length and needle[i] != needle[length]:
7                length = lps[length - 1]
8            if needle[i] == needle[length]:
9                length += 1
10            lps[i] = length
11        j = 0
12        for i, ch in enumerate(haystack):
13            while j and ch != needle[j]:
14                j = lps[j - 1]
15            if ch == needle[j]:
16                j += 1
17            if j == len(needle):
18                return i - j + 1
19        return -1
20
21# Synced seamlessly with LeetHub Pro
22# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
23# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna