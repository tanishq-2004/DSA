# Last updated: 12/20/2026, 2:20:29 AM
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = nums[0]
        curr_sum = 0
        
        for n in nums:
            if curr_sum<0:
                curr_sum = 0
            curr_sum = curr_sum + n
            max_sum = max(max_sum,curr_sum)
        return max_sum