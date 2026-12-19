# Last updated: 12/20/2026, 2:19:11 AM
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l = 0
        n=len(nums)
        curr_sum=0
        for r in range(k):
            curr_sum += nums[r]
        max_avg = curr_sum/k  

        for r in range(k,n):
            curr_sum += nums[r]
            curr_sum -= nums[l]
            l += 1
            avg = curr_sum/k
            max_avg = max(avg,max_avg)
        return max_avg