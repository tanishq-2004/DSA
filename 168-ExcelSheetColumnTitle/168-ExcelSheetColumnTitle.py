# Last updated: 12/20/2026, 2:20:01 AM
class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        letters = []
        while columnNumber:
            columnNumber, remainder = divmod(columnNumber - 1, 26)
            letters.append(chr(ord("A") + remainder))
        return "".join(reversed(letters))
