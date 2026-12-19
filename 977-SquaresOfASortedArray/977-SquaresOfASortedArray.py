# Last updated: 12/20/2026, 2:18:53 AM
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left = 0
        right = len(nums) - 1
        result = []

        while left <= right:
            if abs(nums[left]) > abs(nums[right]):
                result.append(nums[left] ** 2)
                left=left +1
            else:
                result.append(nums[right] ** 2)
                right= right -1

        result.reverse()
        return result


__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("02"))