# Last updated: 12/20/2026, 2:19:08 AM
from itertools import zip_longest


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def remaining(text: str):
            skips = 0
            for char in reversed(text):
                if char == "#":
                    skips += 1
                elif skips:
                    skips -= 1
                else:
                    yield char

        return all(left == right for left, right in zip_longest(remaining(s), remaining(t)))


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna