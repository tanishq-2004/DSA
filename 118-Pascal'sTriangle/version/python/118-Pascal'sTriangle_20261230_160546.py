# Last updated: 12/30/2026, 4:05:46 PM
1class Solution:
2    def generate(self, numRows: int) -> list[list[int]]:
3        triangle = []
4        for i in range(numRows):
5            row = [1] * (i + 1)
6            for j in range(1, i):
7                row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
8            triangle.append(row)
9        return triangle