# 左上角：当前为第0行&当前为第0列 + 当前为第0行&左边的一列为空 + 当前为第0列&上面的一行为空 + 左边的一列为空&上面的一行为空
# 右下角：当前为第m-1行&当前为第n-1列 + 当前为第m-1行&右边的一列为空 + 当前为第n-1列&下面的一行为空 + 下面的一行为空&右边的一列为空
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        m, n = len(land), len(land[0])
        visited = [[False]*n for _ in range(m)]
        res = []
        def dfs(x, y, ans):
            visited[x][y] = True
            # 判断是否为农场组的左上角
            if (x==0 or land[x-1][y] == 0) and (y==0 or land[x][y-1]==0):
                ans[0], ans[1] = x, y
            if (x==m-1 or land[x+1][y] == 0) and (y==n-1 or land[x][y+1]==0):
                ans[2], ans[3] = x, y
            for i, j in directions:
                next_x, next_y = x+i, y+j
                if next_x<0 or next_y<0 or next_x>=m or next_y>=n:
                    continue
                if land[next_x][next_y]==1 and not visited[next_x][next_y]:
                    dfs(next_x, next_y, ans)
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and land[i][j]==1:
                    ans = [-1, -1, -1, -1]
                    dfs(i, j, ans) # ans为当前(i, j)的最左上角和最右下角的索引
                    res.append(ans)
        return res
        