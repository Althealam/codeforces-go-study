# 金字塔的高度
# - 如果(i, j)本身不是肥沃的，那么最大的金字塔的高度为-1
# - 如果(i, j)本身是肥沃的，但是它无法作为任何金字塔的顶端，那么最大的金字塔的高度为-1
# - 如果(i, j)本身是肥沃的，以它为顶端的最大金字塔有x行，那么最大的金字塔的高度为x-1
# 记录金字塔的高度为f[i, j] -> 只要(i, j)为肥沃的，那么以(i, j)为顶端的金字塔的高度为1, 2, ..., f[i, j] -> 一共有f[i, j]个金字塔 -> 所有f[i, j]的和为金字塔的总数

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        return self.solve(grid)+self.solve(grid[::-1])

    def solve(self, grid):
        m, n = len(grid), len(grid[0])
        @cache
        def dfs(i, j):
            if i==m or j<0 or j==n or grid[i][j]==0:
                return 0
            return min(dfs(i+ j-1), dfs(i+1, j), dfs(i+1, j+1))+1
        return sum(max(dfs(i, j)-1,0) for i in range(m) for j in range(n))