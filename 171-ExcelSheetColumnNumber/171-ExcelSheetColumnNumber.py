# Last updated: 12/20/2026, 2:19:58 AM
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        column_number = 0
        for letter in columnTitle:
            digit = ord(letter) - ord("A") + 1
            column_number = column_number * 26 + digit
        return column_number
