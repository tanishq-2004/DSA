# Last updated: 12/20/2026, 2:18:57 AM
class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        left, right = 0, len(arr)
        while left < right:
            mid = (left + right) // 2
            missing_before = arr[mid] - mid - 1
            if missing_before < k:
                left = mid + 1
            else:
                right = mid
        return left + k
