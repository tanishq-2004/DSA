# Last updated: 12/20/2026, 2:19:30 AM
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.Counter(nums)
        return [num for num, freq in count.most_common(k)]
