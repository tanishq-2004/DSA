# Last updated: 12/20/2026, 2:18:59 AM
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l =0
        max_num = 0
        for r in range(len(nums)):
            if nums[r]==0:
                k -= 1
            if k<0:
                if nums[l]==0:
                    k += 1
                l += 1
            w = r-l+1
            max_num = max(max_num,w)   
        return max_num
            