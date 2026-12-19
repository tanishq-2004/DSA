# Last updated: 12/20/2026, 2:19:49 AM
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s = set()
        for n in nums:
            if n in s:
                return True
            s.add(n)

        return False