# Last updated: 12/20/2026, 2:19:25 AM
class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        num &= (1 << 32) - 1
        digits = "0123456789abcdef"
        result = []
        while num:
            result.append(digits[num & 15])
            num >>= 4
        return "".join(reversed(result))
