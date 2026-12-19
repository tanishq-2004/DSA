# Last updated: 12/20/2026, 2:19:57 AM
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        last_s = {}
        last_t = {}
        for index, (left, right) in enumerate(zip(s, t)):
            if last_s.get(left) != last_t.get(right):
                return False
            last_s[left] = index
            last_t[right] = index
        return True
