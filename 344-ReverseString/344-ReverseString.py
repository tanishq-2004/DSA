# Last updated: 12/20/2026, 2:19:33 AM
class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
    """
        
        left =0
        right = len(s)-1

        while left < right:
            s[left],s[right] = s[right],s[left]
            left += 1
            right -= 1
        return s
        
