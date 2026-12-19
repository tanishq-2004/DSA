# Last updated: 12/20/2026, 2:18:52 AM
from collections import Counter
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        count = Counter(text)
        return min(count['b'], count['a'], count['l']//2, count['o']//2, count['n'] )